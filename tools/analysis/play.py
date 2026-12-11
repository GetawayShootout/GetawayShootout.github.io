import sys, time, threading, functools, http.server, socketserver
from playwright.sync_api import sync_playwright
root=sys.argv[1]; out=sys.argv[2]
seq=sys.argv[3] if len(sys.argv)>3 else "click:480,455;wait:6;shot"
boot=float(sys.argv[4]) if len(sys.argv)>4 else 24
logs=[]
class H(http.server.SimpleHTTPRequestHandler):
    def do_POST(self): self.send_response(200); self.send_header('Content-Length','0'); self.end_headers()
    def log_message(self,fmt,*a):
        if len(a)>1 and str(a[1])!='200': logs.append('HTTP '+str(a[1])+' '+str(a[0]))
H2=functools.partial(H,directory=root)
class S(socketserver.ThreadingMixIn,http.server.HTTPServer): daemon_threads=True; allow_reuse_address=True
srv=S(('127.0.0.1',0),H2); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--autoplay-policy=no-user-gesture-required"])
    ctx=b.new_context(viewport={'width':960,'height':540})
    ctx.route("**/*",lambda r: r.continue_() if r.request.url.startswith('http://127.0.0.1') else r.abort())
    pg=ctx.new_page()
    pg.on("console",lambda m: logs.append(m.type+': '+m.text[:300]))
    pg.on("pageerror",lambda e: logs.append("PAGEERROR: "+str(e)[:300]))
    pg.goto(f"http://127.0.0.1:{port}/"+__import__("os").environ.get("PAGE","index.html"),wait_until="commit"); pg.wait_for_timeout(int(boot*1000))
    n=0
    for step in seq.split(';'):
        k,_,v=step.partition(':')
        if k=='click': x,y=map(int,v.split(',')); pg.mouse.click(x,y)
        elif k=='wait': pg.wait_for_timeout(int(float(v)*1000))
        elif k=='key': pg.keyboard.press(v)
        elif k=='down': pg.keyboard.down(v)
        elif k=='up': pg.keyboard.up(v)
        elif k=='shot': n+=1; pg.screenshot(path=f"{out}_{n}.png")
    b.close()
open(out+"_console.txt","w").write("\n".join(logs))
print("shots:",n,"console lines:",len(logs))
