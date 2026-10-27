#!/usr/bin/env python3
"""Read-only MCP/relay smoke test; never changes the Figma canvas."""
import subprocess, json, threading, queue, time, http.client
from pathlib import Path
root=Path(__file__).resolve().parents[1]
server=root/"node_modules/@figwright/mcp/dist/index.mjs"
report={"version":"0.6.0","scope":"local server only; no Figma document writes"}
p=subprocess.Popen(["/usr/local/bin/node",str(server)],cwd=root,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,bufsize=1)
messages=queue.Queue()
def reader():
    for line in p.stdout:
        try: messages.put(json.loads(line))
        except json.JSONDecodeError: pass
threading.Thread(target=reader,daemon=True).start()
errors=[]
def err_reader():
    for line in p.stderr: errors.append(line.strip())
threading.Thread(target=err_reader,daemon=True).start()
def request(i,method,params):
    p.stdin.write(json.dumps({"jsonrpc":"2.0","id":i,"method":method,"params":params})+"\n");p.stdin.flush()
    until=time.monotonic()+15
    while time.monotonic()<until:
        try: msg=messages.get(timeout=.5)
        except queue.Empty:
            if p.poll() is not None: raise RuntimeError("Server exited: "+" ".join(errors[-5:]))
            continue
        if msg.get("id")==i:
            if "error" in msg: raise RuntimeError(json.dumps(msg["error"]))
            return msg["result"]
    raise TimeoutError(method)
def health(headers):
    c=http.client.HTTPConnection("127.0.0.1",3055,timeout=3)
    c.request("GET","/ping",headers={"Content-Type":"application/json",**headers})
    r=c.getresponse();data=r.read();c.close()
    return {"status":r.status,"body":data.decode()[:500]}
try:
    initial=request(1,"initialize",{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"proplay-install-smoke-test","version":"1.0.0"}})
    report["initialize"]={"protocolVersion":initial.get("protocolVersion"),"serverInfo":initial.get("serverInfo")}
    p.stdin.write(json.dumps({"jsonrpc":"2.0","method":"notifications/initialized"})+"\n");p.stdin.flush()
    listing=request(2,"tools/list",{})
    tools=listing.get("tools",[])
    report["toolCount"]=len(tools)
    names={t["name"] for t in tools}
    report["keyToolsPresent"]={n:n in names for n in ["ping","get_metadata","get_screenshot","create_frame","create_text","create_component","batch"]}
    report["tools"]=[{"name":t["name"],"inputSchema":t.get("inputSchema")} for t in tools]
    report["ping"]=request(3,"tools/call",{"name":"ping","arguments":{}})
    report["relayHealth"]=health({})
    report["hostGuard"]=health({"Host":"untrusted.example:3055"})
    report["originGuard"]=health({"Origin":"https://untrusted.example"})
    report["serverOnlyPassed"]=bool(report["toolCount"] and report["relayHealth"]["status"]==200 and report["hostGuard"]["status"]==403 and report["originGuard"]["status"]==403)
    report["liveFigmaConnected"]=False
finally:
    p.terminate()
    try:p.wait(timeout=5)
    except subprocess.TimeoutExpired:p.kill();p.wait()
    report["stderrTail"]=errors[-8:]
    (root/"tests/smoke-test-results.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps({k:v for k,v in report.items() if k!="tools"},indent=2))

