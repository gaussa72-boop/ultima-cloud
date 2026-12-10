"""CyberShield WSGI request guard for ULTIMA Flask services."""
import logging, os, re
from urllib.parse import unquote
log=logging.getLogger("cybershield.waf")
_ALLOWED={"GET","HEAD","POST","PUT","PATCH","DELETE","OPTIONS"}
_BAD_PATH=re.compile(r"(%00|%0d|%0a|%2e%2e)",re.I)
_BAD_QUERY=[re.compile(r"(?i)(?:union\s+all\s+select|union\s+select)"),re.compile(r"(?i)(?:<\s*script\b|javascript\s*:)"),re.compile(r"(?i)(?:/etc/passwd|\.\./\.\./)"),re.compile(r"(?i)(?:sleep\s*\(\s*\d+\s*\)|benchmark\s*\()")]
class CyberShieldWAF:
 def __init__(self,app):
  self.app=app
  self.enabled=os.getenv("CYBER_SHIELD_WAF_ENABLED","true").lower()=="true"
 def __call__(self,environ,start_response):
  if self.enabled:
   method=(environ.get("REQUEST_METHOD") or "GET").upper()
   path=environ.get("PATH_INFO","") or ""
   query=unquote(environ.get("QUERY_STRING","") or "")
   rule=None
   if method not in _ALLOWED: rule="CS-METHOD"
   elif len(path)>2048 or len(query)>8192: rule="CS-REQUEST-SIZE"
   elif "\x00" in path or "\r" in path or "\n" in path or "../" in path or "..\\" in path or _BAD_PATH.search(path): rule="CS-PATH-TRAVERSAL"
   elif any(p.search(query) for p in _BAD_QUERY): rule="CS-INJECTION-SIGNATURE"
   else:
    length=environ.get("CONTENT_LENGTH","")
    try:
     if length and int(length)>2*1024*1024: rule="CS-BODY-SIZE"
    except (TypeError,ValueError): rule="CS-CONTENT-LENGTH"
   if rule:
    log.warning("blocked rule=%s method=%s path=%s remote=%s",rule,method,path,environ.get("REMOTE_ADDR"))
    body=b'{"error":"Request blocked by CyberShield","rule":"%s"}'%rule.encode("ascii")
    start_response("403 Forbidden",[("Content-Type","application/json; charset=utf-8"),("Content-Length",str(len(body))),("Cache-Control","no-store"),("X-Content-Type-Options","nosniff")])
    return [body]
  def secured(status,headers,exc_info=None):
   names={k.lower() for k,v in headers}
   for k,v in [("X-Content-Type-Options","nosniff"),("X-Frame-Options","SAMEORIGIN"),("Referrer-Policy","strict-origin-when-cross-origin"),("Permissions-Policy","camera=(), microphone=(), geolocation=()")]:
    if k.lower() not in names: headers.append((k,v))
   if environ.get("wsgi.url_scheme")=="https" and "strict-transport-security" not in names: headers.append(("Strict-Transport-Security","max-age=31536000; includeSubDomains"))
   return start_response(status,headers,exc_info)
  return self.app(environ,secured)
