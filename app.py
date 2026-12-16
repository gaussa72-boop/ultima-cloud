import os
from datetime import datetime, timezone
from functools import wraps
from flask import Flask, request, redirect, url_for, session, render_template_string, abort
from werkzeug.security import check_password_hash
from werkzeug.middleware.proxy_fix import ProxyFix

app = Flask(__name__)
from cybershield_waf import CyberShieldWAF
app.wsgi_app = CyberShieldWAF(app.wsgi_app)
app.secret_key = os.environ.get("SESSION_SECRET", "")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SECURE=True,
                  SESSION_COOKIE_SAMESITE="Lax", PERMANENT_SESSION_LIFETIME=1800)

PAGE = """<!doctype html><html lang="de"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ULTIMA Data Central</title>
<style>body{margin:0;background:#090d18;color:#edf2f7;font:15px system-ui}.wrap{max-width:1000px;margin:6vh auto;padding:24px}.card{background:#121d30;border:1px solid #2a3b55;border-radius:16px;padding:22px;margin:14px 0}h1{color:#e4c477}.muted{color:#9caac0}.tag{color:#65dce0}input,button{padding:12px;border-radius:9px;border:1px solid #52647e;background:#0b1524;color:white}button{background:#e4c477;color:#101827;font-weight:700}</style>
<div class="wrap"><div class="tag">ULTIMA · PRIVATE CONTROL PLANE</div><h1>Data Central</h1>{{ body|safe }}</div><script src="https://ultima-agent-intelligence.onrender.com/ultima-site-shell.js" defer></script></html>"""

def admin_credentials_configured():
    return bool(os.environ.get("ADMIN_EMAIL") and os.environ.get("ADMIN_PASSWORD_HASH")
                and len(app.secret_key) >= 32)

def database_ready():
    database_url = os.environ.get("DATABASE_URL", "").strip()
    if not database_url:
        return False
    try:
        import psycopg
        with psycopg.connect(database_url, connect_timeout=3) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1")
                return cur.fetchone() == (1,)
    except Exception:
        return False

def configured():
    return admin_credentials_configured() and database_ready()

def admin_required(fn):
    @wraps(fn)
    def inner(*args, **kwargs):
        if not configured():
            abort(503, "Adminzugang noch nicht konfiguriert.")
        if session.get("admin_email") != os.environ["ADMIN_EMAIL"]:
            return redirect(url_for("login"))
        return fn(*args, **kwargs)
    return inner

@app.get("/health")
def health():
    admin_ready = admin_credentials_configured()
    db_ready = database_ready()
    ready = admin_ready and db_ready
    return {
        "status": "ok" if ready else "blocked",
        "service": "ultima-data-central",
        "admin_configured": admin_ready,
        "database_ready": db_ready,
    }, 200 if ready else 503

@app.get("/")
def index():
    if not configured():
        body = '<div class="card"><h2>Einrichtung ausstehend</h2><p class="muted">Das Dashboard bleibt gesperrt, bis ADMIN_EMAIL, ADMIN_PASSWORD_HASH und SESSION_SECRET ausschließlich in den Render-Environment-Einstellungen gesetzt und geprüft wurden.</p><p>Es werden keine Nutzerdaten angezeigt oder übertragen.</p></div>'
    else:
        body = '<div class="card"><p>Geschützter Superadmin-Zugang</p><a href="/login">Anmelden</a></div>'
    return render_template_string(PAGE, body=body)

@app.route("/login", methods=["GET","POST"])
def login():
    if not configured():
        abort(503, "Adminzugang noch nicht konfiguriert.")
    if request.method == "POST":
        email = request.form.get("email","").strip().lower()
        password = request.form.get("password","")
        if email == os.environ["ADMIN_EMAIL"].strip().lower() and check_password_hash(os.environ["ADMIN_PASSWORD_HASH"], password):
            session.clear()
            session["admin_email"] = email
            session.permanent = True
            return redirect(url_for("dashboard"))
        body = '<div class="card"><p class="muted">E-Mail oder Passwort stimmt nicht. Bitte prüfe die in Render gesetzte ADMIN_EMAIL und den dazugehörigen ADMIN_PASSWORD_HASH.</p><form method="post"><label>E-Mail<br><input name="email" type="email" autocomplete="username" required></label><p><label>Passwort<br><input name="password" type="password" autocomplete="current-password" required></label></p><button>Anmelden</button></form></div>'
        return render_template_string(PAGE, body=body), 401
    body = '<div class="card"><form method="post"><label>E-Mail<br><input name="email" type="email" autocomplete="username" required></label><p><label>Passwort<br><input name="password" type="password" autocomplete="current-password" required></label></p><button>Anmelden</button></form></div>'
    return render_template_string(PAGE, body=body)

@app.get("/admin")
@admin_required
def dashboard():
    body = """<div class="card"><h2>Superadmin · gaussa72</h2><p class="muted">Datenquellen werden erst nach Einrichtung dedizierter Read-only-Zugänge und geprüfter Datenadapter eingebunden.</p>
    <ul><li>PostgreSQL-Instanzen: 4 im Render-Workspace inventarisiert</li><li>Nutzerprofile: noch nicht abgefragt</li><li>Kontostatus / Registrierungen: noch nicht abgefragt</li><li>Statistiken: noch nicht abgefragt</li></ul>
    <p>Bestehende Datenbanken werden nicht verändert. Keine Passwörter, Tokens oder Zahlungsdaten werden angezeigt.</p>
    <h3>Assistenz & Sicherheit</h3>
    <p><a href="https://ultima-agent-intelligence.onrender.com/copilot.html" target="_blank" rel="noopener">AUREALIS Copilot öffnen</a> · <a href="https://ultima-agent-intelligence.onrender.com/cybershield.html" target="_blank" rel="noopener">CyberShield Security Center öffnen</a></p>
    <p class="muted">Gerätefunktionen erfordern einen installierten lokalen Companion; Website-Schutz wird je Service/Edge-Provider separat verifiziert.</p>
    <form method="post" action="/logout"><button>Abmelden</button></form></div>"""
    return render_template_string(PAGE, body=body)

@app.post("/logout")
@admin_required
def logout():
    session.clear()
    return redirect(url_for("index"))


# --- ULTIMA Master Cloud: protected service inventory dashboard ---
import json
from html import escape as html_escape
from pathlib import Path

@app.get("/cloud")
@admin_required
def cloud_dashboard():
    inventory_path = Path(__file__).with_name("cloud_inventory.json")
    try:
        inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        inventory = {"generatedAt": "unavailable", "total": 0, "services": []}
    all_services = inventory.get("services", [])
    services = [item for item in all_services if item.get("centralIntegration", True)]
    excluded_count = len(all_services) - len(services)
    rows = []
    for item in services:
        rows.append(
            "<tr>"
            f"<td>{html_escape(str(item.get('name', '')))}</td>"
            f"<td>{html_escape(str(item.get('type', '')))}</td>"
            f"<td>{html_escape(str(item.get('workspace', '')))}</td>"
            f"<td>{html_escape(str(item.get('plan', '')))}</td>"
            f"<td>{html_escape(str(item.get('status', '')))}</td>"
            f"<td>{html_escape(str(item.get('branch', '')))}</td>"
            f"<td><a rel='noopener' target='_blank' href='{html_escape(str(item.get('url', '')), quote=True)}'>Website</a></td>"
            f"<td><a rel='noopener' target='_blank' href='{html_escape(str(item.get('repository', '')), quote=True)}'>GitHub</a></td>"
            "</tr>"
        )
    body = (
        "<div class='card'><h2>Master Cloud · Service Control</h2>"
        f"<p>{len(services)} eingebundene Render-Dienste · {excluded_count} ausgeschlossene Projekt-Dienste · Stand {html_escape(str(inventory.get('generatedAt', '')))}</p>"
        "<p class='muted'>Übersicht aus drei verbundenen Render-Workspaces. Keine Zugangsdaten oder Umgebungsvariablen werden angezeigt.</p>"
        "<input id='filter' placeholder='Webseiten, Projekte oder Workspace suchen' style='width:min(100%,520px)'>"
        "<div style='overflow:auto;margin-top:18px'><table id='services' style='width:100%;border-collapse:collapse;min-width:900px'>"
        "<thead><tr><th>Name</th><th>Typ</th><th>Workspace</th><th>Plan</th><th>Status</th><th>Branch</th><th>Live</th><th>Repository</th></tr></thead>"
        f"<tbody>{''.join(rows)}</tbody></table></div></div>"
        "<script>document.getElementById('filter').addEventListener('input',function(){const q=this.value.toLowerCase();document.querySelectorAll('#services tbody tr').forEach(r=>r.hidden=!r.innerText.toLowerCase().includes(q));});</script>"
    )
    return render_template_string(PAGE, body=body)


# --- Authenticated content archive API (requires migration 002 + DATABASE_URL) ---
import hashlib
import hmac
from datetime import datetime
from flask import jsonify

def _ingest_authorized():
    expected = os.environ.get("ULTIMA_INGEST_TOKEN", "")
    supplied = request.headers.get("X-ULTIMA-INGEST-TOKEN", "")
    return bool(expected and supplied and hmac.compare_digest(expected, supplied))

def _archive_connection():
    database_url = os.environ.get("DATABASE_URL", "").strip()
    if not database_url:
        raise RuntimeError("DATABASE_URL is not configured")
    import psycopg
    return psycopg.connect(database_url, connect_timeout=5)

def _sync_site_registry(conn):
    registry_path = Path(__file__).with_name("sites.json")
    sites = json.loads(registry_path.read_text(encoding="utf-8"))
    with conn.cursor() as cur:
        for site in sites:
            origin = str(site.get("origin", "")).strip()
            slug = str(site.get("slug", "")).strip()
            name = str(site.get("name", "")).strip()
            if not slug or not name or not origin.startswith("https://"):
                continue
            cur.execute(
                """INSERT INTO site_registry(slug,name,origin,is_active,show_in_directory)
                   VALUES(%s,%s,%s,%s,%s)
                   ON CONFLICT(slug) DO UPDATE SET name=EXCLUDED.name,origin=EXCLUDED.origin,
                   is_active=EXCLUDED.is_active,show_in_directory=EXCLUDED.show_in_directory,
                   updated_at=now()""",
                (slug,name,origin,bool(site.get("is_active", True)),True)
            )

@app.get("/api/sites")
def public_site_registry():
    registry_path = Path(__file__).with_name("sites.json")
    try:
        sites = json.loads(registry_path.read_text(encoding="utf-8"))
        return jsonify({"count":len(sites),"sites":sites})
    except (OSError,ValueError):
        return jsonify(error="Website-Verzeichnis ist nicht verfügbar."),503

@app.post("/api/content")
def ingest_content():
    if not _ingest_authorized():
        return jsonify(error="Nicht autorisiert."),401
    data = request.get_json(silent=True) or {}
    source_system = str(data.get("source_system","")).strip()[:100]
    source_id = str(data.get("source_id","")).strip()[:255] or None
    content_type = str(data.get("content_type","other")).strip()
    title = str(data.get("title","")).strip()
    body = str(data.get("body","")).strip()
    site_slug = str(data.get("site_slug","")).strip() or None
    summary = str(data.get("summary","")).strip() or None
    language = str(data.get("language","de")).strip()[:12] or "de"
    tags = data.get("tags",[])
    if not isinstance(tags,list):
        return jsonify(error="tags muss eine Liste sein."),400
    tags = [str(tag)[:80] for tag in tags[:30]]
    allowed = {"update","report","story","forum_post","comment","article","idea","event","document","other"}
    if not source_system or not title or not body or content_type not in allowed:
        return jsonify(error="source_system, title, body und ein gültiger content_type sind erforderlich."),400
    if len(title)>500 or len(body)>100000:
        return jsonify(error="Titel oder Inhalt überschreitet das Größenlimit."),413
    digest = hashlib.sha256((source_system+"\n"+(source_id or "")+"\n"+title+"\n"+body).encode("utf-8")).hexdigest()
    try:
        with _archive_connection() as conn:
            _sync_site_registry(conn)
            with conn.cursor() as cur:
                cur.execute(
                    """INSERT INTO content_items
                    (source_system,source_id,site_slug,content_type,title,body,summary,language,
                     status,visibility,author_type,author_id,tags,metadata,content_hash,occurred_at)
                    VALUES(%s,%s,%s,%s,%s,%s,%s,%s,'draft','private','system',%s,%s,%s,%s,%s)
                    ON CONFLICT DO NOTHING RETURNING id""",
                    (source_system,source_id,site_slug,content_type,title,body,summary,language,
                     str(data.get("author_id",""))[:255] or None,tags,
                     json.dumps(data.get("metadata",{}) if isinstance(data.get("metadata",{}),dict) else {}),
                     digest,data.get("occurred_at"))
                )
                row=cur.fetchone()
            conn.commit()
        return jsonify(ok=True,created=bool(row),id=str(row[0]) if row else None,status="draft",visibility="private"),201 if row else 200
    except RuntimeError as exc:
        return jsonify(error=str(exc)),503
    except Exception:
        app.logger.exception("Content archive ingest failed")
        return jsonify(error="Archivierung fehlgeschlagen. Datenbank und Migration prüfen."),503

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT","10000")))
