import os,json,re
from playwright.sync_api import sync_playwright
T=os.environ["CAMPUS_DIR"]
A=os.path.join(os.environ["CAMPUS_DIR"],"assets/audio")
with sync_playwright() as p:
    b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]); pg=b.new_page(); errs=[]
    pg.on("pageerror",lambda e:errs.append(str(e)[:120]))
    pg.goto(f"file://{T}/ingles.html"); pg.wait_for_timeout(500)
    info=pg.evaluate("()=>({n:UNITS.length, lv:[...new Set(UNITS.map(u=>u.lvl||u.level||u.nivel||u.l))].slice(0,12), keys:Object.keys(UNITS[0]), aud:Object.keys(AUD).length, files:[...new Set(Object.values(AUD))].length})")
    print(info)
    files=pg.evaluate("[...new Set(Object.values(AUD))]")
    miss=[f for f in files if not os.path.exists(os.path.join(A,f))]
    print("audio referenciado",len(files),"faltan",len(miss),miss[:3])
    # tamaño válido de mp3
    small=[f for f in files if os.path.exists(os.path.join(A,f)) and os.path.getsize(os.path.join(A,f))<1000]
    print("mp3 <1KB",len(small))
    # reproducir un audio
    ok=pg.evaluate("""async()=>{const f=Object.values(AUD)[0];const a=new Audio('assets/audio/'+f);return await new Promise(r=>{a.oncanplaythrough=()=>r('canplay '+a.duration.toFixed(1)+'s');a.onerror=()=>r('error');setTimeout(()=>r('timeout'),4000)})}""")
    print("reproducción:",ok); print("errs",errs)
    b.close()
