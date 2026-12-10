#!/usr/bin/env python3
"""AUREALIS Copilot local companion. Python 3.9+, standard library only.
Loopback-only; fixed diagnostic actions only; never accepts shell text.
"""
import argparse, json, os, platform, secrets, shutil, subprocess, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

ROOT=Path.home()
BASE=ROOT/".ultima-copilot"
CONFIG=BASE/"config.json"
LOG=BASE/"copilot.log"
HOST="127.0.0.1"
PORT=8766
ACTIONS={
 "python_version": ["python3","--version"],
 "git_version": ["git","--version"],
 "git_status": ["git","status","--short","--branch"],
 "disk_usage": None,
 "system_version": None,
}
def load():
 BASE.mkdir(parents=True,exist_ok=True)
 if not CONFIG.exists():
  CONFIG.write_text(json.dumps({"pairing_token":secrets.token_urlsafe(32),"allowed_origins":["https://ultima-agent-intelligence.onrender.com"]},indent=2),encoding="utf-8")
 os.chmod(str(CONFIG),0o600)
 return json.loads(CONFIG.read_text(encoding="utf-8"))
def log(event):
 BASE.mkdir(parents=True,exist_ok=True)
 with open(LOG,"a",encoding="utf-8") as f: f.write(time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())+" "+event.replace("\n"," ")[:300]+"\n")
def run_action(action):
 if action=="system_version": return {"platform":platform.platform(),"python":platform.python_version(),"machine":platform.machine()}\n if action=="disk_usage":\n  usage=shutil.disk_usage(str(ROOT))\n  return {"total_bytes":usage.total,"used_bytes":usage.used,"free_bytes":usage.free}
 cmd=ACTIONS.get(action)
 if not cmd: raise ValueError("Aktion nicht freigegeben.")
 try:
  result=subprocess.run(cmd,cwd=str(ROOT),capture_output=True,text=True,timeout=12,check=False)
  return {"exit_code":result.returncode,"stdout":result.stdout[:4000],"stderr":result.stderr[:1000]}
 except FileNotFoundError:
  return {"error":"Programm nicht installiert oder nicht im PATH."}
 except subprocess.TimeoutExpired:
  return {"error":"Diagnose nach 12 Sekunden abgebrochen."}
class Handler(BaseHTTPRequestHandler):
 def send_json(self,status,data):
  body=json.dumps(data,ensure_ascii=False).encode("utf-8")
  self.send_response(status); self.send_header("Content-Type","application/json; charset=utf-8"); self.send_header("Content-Length",str(len(body))); self.send_header("Cache-Control","no-store"); self.send_header("X-Content-Type-Options","nosniff")
  origin=self.headers.get("Origin","")
  if origin in load().get("allowed_origins",[]):
   self.send_header("Access-Control-Allow-Origin",origin); self.send_header("Vary","Origin"); self.send_header("Access-Control-Allow-Headers","Authorization, Content-Type"); self.send_header("Access-Control-Allow-Methods","GET, POST, OPTIONS")
  self.end_headers(); self.wfile.write(body)
 def do_OPTIONS(self):
  origin=self.headers.get("Origin","")
  if origin not in load().get("allowed_origins",[]): return self.send_json(403,{"error":"Origin nicht freigegeben."})
  self.send_response(204); self.send_header("Access-Control-Allow-Origin",origin); self.send_header("Vary","Origin"); self.send_header("Access-Control-Allow-Headers","Authorization, Content-Type"); self.send_header("Access-Control-Allow-Methods","GET, POST, OPTIONS"); self.end_headers()
 def do_GET(self):
  if self.path!="/health": return self.send_json(404,{"error":"Not found"})
  return self.send_json(200,{"status":"ready","mode":"local-only","pairing_required":True,"actions":sorted(ACTIONS.keys())})
 def do_POST(self):
  if self.path!="/api/run": return self.send_json(404,{"error":"Not found"})
  cfg=load(); expected="Bearer "+cfg.get("pairing_token","")
  if not secrets.compare_digest(self.headers.get("Authorization",""),expected): return self.send_json(401,{"error":"Pairing-Token ungültig."})
  try:
   length=int(self.headers.get("Content-Length","0"))
   if length>2048: return self.send_json(413,{"error":"Request zu groß."})
   payload=json.loads(self.rfile.read(length) or b"{}")
   action=payload.get("action")
   if action not in ACTIONS: return self.send_json(400,{"error":"Nur freigegebene Diagnoseaktionen sind ausführbar."})
   result=run_action(action); log("approved diagnostic action "+action)
   return self.send_json(200,{"ok":True,"action":action,"result":result})
  except Exception as e:
   log("request rejected: "+str(e)); return self.send_json(400,{"error":str(e)})
 def log_message(self,fmt,*args): log("http "+(fmt%args))
def self_test():
 cfg=load(); assert cfg.get("pairing_token"); assert HOST=="127.0.0.1"
 print("OK: local companion initialized"); print("Python:",platform.python_version()); print("Actions:",", ".join(sorted(ACTIONS))); print("Pairing token stored in:",CONFIG); print("Open dashboard at https://ultima-agent-intelligence.onrender.com/copilot.html")
if __name__=="__main__":
 p=argparse.ArgumentParser(); p.add_argument("--self-test",action="store_true"); a=p.parse_args()
 if a.self_test: self_test()
 else:
  load(); self_test(); print("Listening on http://127.0.0.1:%s"%PORT); ThreadingHTTPServer((HOST,PORT),Handler).serve_forever()
