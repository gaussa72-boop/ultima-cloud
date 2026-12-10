#!/usr/bin/env python3
"""ULTIMA local-first GitHub metadata worker; Python 3.9+, stdlib only."""
import argparse, datetime, json, os, sqlite3, subprocess, threading, time, urllib.error, urllib.parse, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE = Path.home() / "Library" / "Application Support" / "UltimaMacWorker"
LOGS = Path.home() / "Library" / "Logs" / "UltimaMacWorker"
DB = BASE / "ultima_local.db"
CONFIG = BASE / "config.json"
SERVICE = "ultima-github-token"
LOCK = threading.Lock()
SKIP = (".env", "secret", "credential", "password", "token", "private_key", "id_rsa", "id_ed25519", ".pem", ".p12", "wallet")
DEFAULT_CONFIG = {"repositories":["gaussa72-boop/ultima-cloud"],"max_commits":30,"sync_interval_minutes":60,"max_files":5000,"port":8765,"dashboard_host":"127.0.0.1"}

def stamp():
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")

def log(msg):
    LOGS.mkdir(parents=True, exist_ok=True)
    with open(LOGS / "worker.log", "a", encoding="utf-8") as f:
        f.write("[%s] %s\n" % (stamp(), str(msg).replace("\n", " ")))

def config():
    BASE.mkdir(parents=True, exist_ok=True)
    if not CONFIG.exists():
        CONFIG.write_text(json.dumps(DEFAULT_CONFIG, indent=2) + "\n", encoding="utf-8")
        os.chmod(CONFIG, 0o600)
        log("Standardkonfiguration neu erstellt.")
    try:
        data = json.loads(CONFIG.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("Die oberste JSON-Ebene muss ein Objekt sein.")
        merged = dict(DEFAULT_CONFIG)
        merged.update(data)
        if not isinstance(merged.get("repositories"), list):
            raise ValueError("'repositories' muss eine Liste sein.")
        if merged.get("dashboard_host") not in ("127.0.0.1", "localhost"):
            raise ValueError("Dashboard darf nur an localhost gebunden sein.")
        merged["port"] = int(merged["port"])
        merged["sync_interval_minutes"] = max(5, int(merged["sync_interval_minutes"]))
        merged["max_commits"] = max(1, min(100, int(merged["max_commits"])))
        merged["max_files"] = max(1, min(20000, int(merged["max_files"])))
        return merged
    except Exception as exc:
        backup = CONFIG.with_name("config.json.invalid-" + datetime.datetime.now().strftime("%Y%m%d-%H%M%S"))
        try:
            CONFIG.replace(backup)
            log("Ungültige config.json gesichert unter %s (%s)" % (backup.name, exc))
        except OSError as backup_exc:
            raise RuntimeError("config.json ungültig (%s); Sicherung fehlgeschlagen (%s)" % (exc, backup_exc))
        CONFIG.write_text(json.dumps(DEFAULT_CONFIG, indent=2) + "\n", encoding="utf-8")
        os.chmod(CONFIG, 0o600)
        log("Sichere Standardkonfiguration erstellt; bitte Konfiguration prüfen.")
        return dict(DEFAULT_CONFIG)

def token():
    try:
        return subprocess.check_output(["/usr/bin/security","find-generic-password","-s",SERVICE,"-w"], stderr=subprocess.DEVNULL).decode().strip()
    except Exception:
        return ""

def connect():
    BASE.mkdir(parents=True, exist_ok=True)
    c=sqlite3.connect(str(DB), timeout=30)
    c.row_factory=sqlite3.Row
    c.execute("PRAGMA journal_mode=WAL")
    c.executescript("""
    CREATE TABLE IF NOT EXISTS repositories(full_name TEXT PRIMARY KEY, description TEXT, private INTEGER, default_branch TEXT, html_url TEXT, pushed_at TEXT, synced_at TEXT);
    CREATE TABLE IF NOT EXISTS branches(repo TEXT, name TEXT, commit_sha TEXT, PRIMARY KEY(repo,name));
    CREATE TABLE IF NOT EXISTS commits(repo TEXT, sha TEXT, message TEXT, author TEXT, committed_at TEXT, html_url TEXT, PRIMARY KEY(repo,sha));
    CREATE TABLE IF NOT EXISTS files(repo TEXT, path TEXT, blob_sha TEXT, size INTEGER, object_type TEXT, indexed_at TEXT, PRIMARY KEY(repo,path));
    CREATE TABLE IF NOT EXISTS sync_runs(id INTEGER PRIMARY KEY AUTOINCREMENT, started TEXT, finished TEXT, status TEXT, repo_count INTEGER, record_count INTEGER, message TEXT);
    """)
    return c

def api(path, key):
    req=urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("Authorization","Bearer "+key)
    req.add_header("User-Agent","ULTIMA-Mac-Worker")
    try:
        with urllib.request.urlopen(req,timeout=25) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        raise RuntimeError("GitHub API HTTP %s: %s"%(e.code,e.read(400).decode("utf-8","replace")))

def allowed_path(path):
    low=path.lower()
    return not any(x in low for x in SKIP) and not any(x in ("/"+low+"/") for x in ("/.git/","/node_modules/","/__pycache__/","/.venv/","/venv/"))

def sync_one(name,key,cfg):
    p=urllib.parse.quote(name,safe="/")
    r=api("/repos/"+p,key)
    branch=r.get("default_branch") or "main"
    bs=api("/repos/"+p+"/branches?per_page=100",key)
    cs=api("/repos/"+p+"/commits?per_page="+str(int(cfg.get("max_commits",30))),key)
    tree=api("/repos/"+p+"/git/trees/"+urllib.parse.quote(branch,safe="")+"?recursive=1",key)
    items=tree.get("tree",[])[:int(cfg.get("max_files",5000))]
    count=0
    with connect() as c:
        c.execute("INSERT OR REPLACE INTO repositories VALUES(?,?,?,?,?,?,?)",(name,r.get("description"),int(bool(r.get("private"))),branch,r.get("html_url"),r.get("pushed_at"),stamp()))
        c.execute("DELETE FROM branches WHERE repo=?",(name,))
        for b in bs:
            c.execute("INSERT OR REPLACE INTO branches VALUES(?,?,?)",(name,b.get("name"),(b.get("commit") or {}).get("sha"))); count+=1
        for item in cs:
            cm=item.get("commit") or {}; au=cm.get("author") or {}
            c.execute("INSERT OR REPLACE INTO commits VALUES(?,?,?,?,?,?)",(name,item.get("sha"),(cm.get("message") or "")[:1000],au.get("name"),au.get("date"),item.get("html_url"))); count+=1
        c.execute("DELETE FROM files WHERE repo=?",(name,))
        for item in items:
            path=item.get("path","")
            if path and allowed_path(path):
                c.execute("INSERT OR REPLACE INTO files VALUES(?,?,?,?,?,?)",(name,path,item.get("sha"),item.get("size"),item.get("type"),stamp())); count+=1
    return count, bool(tree.get("truncated"))

def sync():
    if not LOCK.acquire(False):
        return {"ok":False,"message":"Synchronisierung läuft bereits."}
    runid=None
    try:
        cfg=config(); key=token()
        if not key: raise RuntimeError("GitHub-Token fehlt im macOS-Schlüsselbund.")
        repos=cfg.get("repositories",[])
        if not repos: raise RuntimeError("Keine freigegebenen Repositories in config.json.")
        with connect() as c:
            cur=c.execute("INSERT INTO sync_runs(started,status,message) VALUES(?,?,?)",(stamp(),"running","Start")); runid=cur.lastrowid
        total=0; done=0
        for name in repos:
            if isinstance(name,str) and "/" in name:
                n,truncated=sync_one(name,key,cfg); total+=n; done+=1
                log("Synchronisiert %s; %s Metadatensätze; tree truncated=%s"%(name,n,truncated))
        with connect() as c:
            c.execute("UPDATE sync_runs SET finished=?,status=?,repo_count=?,record_count=?,message=? WHERE id=?",(stamp(),"success",done,total,"Metadaten synchronisiert",runid))
        return {"ok":True,"repositories":done,"records":total}
    except Exception as e:
        log("Sync-Fehler: "+str(e))
        if runid:
            with connect() as c: c.execute("UPDATE sync_runs SET finished=?,status=?,message=? WHERE id=?",(stamp(),"error",str(e)[:800],runid))
        return {"ok":False,"message":str(e)}
    finally:
        LOCK.release()

def status():
    with connect() as c:
        def n(table): return c.execute("SELECT COUNT(*) AS n FROM "+table).fetchone()["n"]
        last=c.execute("SELECT * FROM sync_runs ORDER BY id DESC LIMIT 1").fetchone()
        repos=[dict(x) for x in c.execute("SELECT * FROM repositories ORDER BY full_name")]
    return {"token_configured":bool(token()),"database":str(DB),"repositories":n("repositories"),"branches":n("branches"),"commits":n("commits"),"file_metadata":n("files"),"latest_sync":dict(last) if last else None,"repository_list":repos}

PAGE = """<!doctype html><html lang="de"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ULTIMA Mac Worker</title><style>
body{margin:0;background:#0b1020;color:#e8eef8;font:15px -apple-system,Arial}main{max-width:950px;margin:35px auto;padding:20px}.card{background:#141e32;border:1px solid #2b3c58;border-radius:16px;padding:22px;margin:14px 0}h1{color:#e5c779}.muted{color:#a7b5ca}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:12px}.metric{background:#0d1729;padding:14px;border-radius:12px}.metric b{display:block;font-size:26px;margin-top:8px}button{background:#e5c779;color:#101827;padding:12px 18px;border:0;border-radius:9px;font-weight:bold}a,code{color:#8ee4dc}
</style><main><section class="card"><p class="muted">LOCAL-FIRST · CATALINA · SQLITE + GITHUB</p><h1>ULTIMA Mac Worker</h1><p>Lokale Datenbank und kontrollierte Repository-Metadatensynchronisierung.</p><button onclick="syncNow()">Jetzt synchronisieren</button> <span id="msg"></span></section><section class="card"><h2>Status</h2><div class="grid" id="metrics"></div><p id="token"></p><p class="muted" id="db"></p></section><section class="card"><h2>Repositories</h2><ul id="repos"></ul><p class="muted">Keine Datei-Inhalte, Secrets, Environment-Variablen, Kundendaten, Zahlungsdaten oder privaten Nachrichten werden heruntergeladen.</p></section><section class="card"><h2>Lokale Pfade</h2><p><code>~/Library/Application Support/UltimaMacWorker/</code></p><p><code>~/Library/Logs/UltimaMacWorker/worker.log</code></p></section></main><script>
async function refresh(){let r=await fetch('/api/status'),d=await r.json();let f=[['Repositories',d.repositories],['Branches',d.branches],['Commits',d.commits],['Datei-Metadaten',d.file_metadata]];document.getElementById('metrics').innerHTML=f.map(x=>'<div class="metric">'+x[0]+'<b>'+x[1]+'</b></div>').join('');document.getElementById('token').textContent='GitHub-Keychain: '+(d.token_configured?'verbunden':'Token fehlt');document.getElementById('db').textContent='SQLite: '+d.database;document.getElementById('repos').innerHTML=d.repository_list.map(x=>'<li><a href="'+x.html_url+'" target="_blank">'+x.full_name+'</a> · '+x.default_branch+' · '+x.synced_at+'</li>').join('')||'<li>Noch keine Daten synchronisiert.</li>'}
async function syncNow(){document.getElementById('msg').textContent=' Synchronisierung läuft …';let r=await fetch('/api/sync',{method:'POST'}),d=await r.json();document.getElementById('msg').textContent=d.ok?' Fertig: '+d.repositories+' Repositories, '+d.records+' Datensätze.':' Fehler: '+d.message;refresh()}refresh();setInterval(refresh,15000);
</script></html>"""

class Handler(BaseHTTPRequestHandler):
    def send_data(self,code,data,kind):
        b=data if isinstance(data,bytes) else data.encode("utf-8")
        self.send_response(code); self.send_header("Content-Type",kind); self.send_header("Content-Length",str(len(b))); self.send_header("X-Content-Type-Options","nosniff"); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path=="/": return self.send_data(200,PAGE,"text/html; charset=utf-8")
        if self.path=="/api/status": return self.send_data(200,json.dumps(status(),ensure_ascii=False),"application/json")
        if self.path=="/health": return self.send_data(200,'{"status":"ok","mode":"local-only"}',"application/json")
        return self.send_data(404,"Not found","text/plain")
    def do_POST(self):
        if self.path!="/api/sync": return self.send_data(404,"Not found","text/plain")
        result=sync(); return self.send_data(200 if result.get("ok") else 400,json.dumps(result,ensure_ascii=False),"application/json")
    def log_message(self,fmt,*args): log(fmt%args)

def self_test():
    BASE.mkdir(parents=True,exist_ok=True); LOGS.mkdir(parents=True,exist_ok=True)
    cfg=config()
    with connect() as c: c.execute("SELECT 1")
    print("OK: SQLite initialisiert"); print("DB:",DB); print("Python:",os.sys.version.split()[0]); print("GitHub token:", "vorhanden" if token() else "noch nicht gesetzt"); print("Dashboard:",cfg["dashboard_host"]+":"+str(cfg["port"]))

def scheduled_sync(interval_minutes):
    while True:
        time.sleep(max(5, int(interval_minutes)) * 60)
        result = sync()
        log("Geplanter Sync: " + json.dumps(result, ensure_ascii=False))

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("--self-test",action="store_true"); ap.add_argument("--sync",action="store_true"); args=ap.parse_args()
    if args.self_test: self_test()
    elif args.sync: print(json.dumps(sync(),indent=2,ensure_ascii=False))
    else:
        cfg=config(); host=cfg.get("dashboard_host","127.0.0.1")
        if host not in ("127.0.0.1","localhost"): raise SystemExit("Dashboard muss lokal bleiben.")
        port=int(cfg.get("port",8765)); self_test()
        interval=int(cfg.get("sync_interval_minutes",60))
        threading.Thread(target=scheduled_sync,args=(interval,),daemon=True).start()
        log("Dashboard auf http://127.0.0.1:%s; geplanter Sync alle %s Minuten"%(port,interval))
        ThreadingHTTPServer((host,port),Handler).serve_forever()
