import os,json,re
from playwright.sync_api import sync_playwright
T=os.environ["CAMPUS_DIR"]
R={}
with sync_playwright() as p:
    b=p.chromium.launch()
    ctx=b.new_context(viewport={"width":1100,"height":800}); pg=ctx.new_page(); pg.route("**/fonts.googleapis.com/**", lambda r: r.abort()); ext=set(); errs=[]
    pg.on("request",lambda r: ext.add(r.url.split('/')[2]) if r.url.startswith("http") else None)
    pg.on("pageerror",lambda e:errs.append(str(e)[:120]))
    # --- progreso: completar lección en python y recargar
    pg.goto(f"file://{T}/python.html"); pg.wait_for_timeout(300)
    pg.evaluate("location.hash='LbPY1t0'"); pg.wait_for_timeout(200)
    # Las lecciones tienen vidas: se recuerda la respuesta correcta que muestra la app
    # tras un error y se elige al reaparecer la pregunta, para terminar sin quedarse sin vidas.
    known={}
    for _ in range(80):
        if pg.locator(".endc").count(): break
        o=pg.locator(".opt")
        if o.count() and pg.locator(".opt.sel").count()==0 and pg.locator(".opt.ok").count()==0:
            q=pg.inner_text(".lq") if pg.locator(".lq").count() else ""
            texts=o.all_inner_texts()
            right=known.get(q) or pg.evaluate("""([q,opts])=>{const t=DATA.find(b=>b.label==='PY1').topics[0];
              const e=t.ej.find(e=>e[0]===q);if(e)return String(e[1]);if(q===t.q)return t.o[t.a];
              if(q.startsWith('¿Cuál frase'))return firstSent(t.exp);
              const fp=t.f?t.f.split(' · '):[];return opts.find(x=>fp.includes(x))||null}""",[q,texts])
            pick=texts.index(right) if right in texts else 0
            o.nth(pick).click()
        g=pg.locator("#go")
        if g.count():
            g.click()
            if pg.locator(".opt.ko").count() and pg.locator(".lq").count():
                known[pg.inner_text(".lq")]=pg.inner_text(".opt.ok")
    R["leccion_termina"]=pg.locator(".endc").count()==1
    sk=pg.evaluate("Object.keys(localStorage)"); R["ls_keys"]=sk
    before=pg.evaluate("localStorage.getItem('study_python')")
    pg.reload(); pg.wait_for_timeout(300); pg.evaluate("location.hash=''"); pg.wait_for_timeout(200)
    R["progreso_tras_recarga"]=pg.evaluate("JSON.parse(localStorage.getItem('study_python')).xp")>0
    R["xp_en_pantalla"]=pg.inner_text(".stats")[:60].replace("\n"," ")
    # --- índice refleja progreso
    pg.goto(f"file://{T}/index.html"); pg.wait_for_timeout(500)
    R["index_texto_progreso"]=pg.evaluate("document.getElementById('tot')?.innerText")
    R["index_errs"]=errs[:3]
    # --- simulacro
    pg.goto(f"file://{T}/simulacro.html"); pg.wait_for_timeout(400)
    R["sim_setup_texto"]=pg.inner_text("#app")[:300].replace("\n"," | ")
    R["sim_botones"]=pg.eval_on_selector_all("#app button","e=>e.map(x=>x.innerText.slice(0,40))")
    # --- móvil: desbordamiento horizontal
    ov={}
    ctx2=b.new_context(viewport={"width":375,"height":780},is_mobile=True); m=ctx2.new_page()
    for f,h in (("index.html",""),("python.html",""),("python.html","#bPY1t0"),("python.html","#LbPY1t0"),("matematicas.html","#bAt0"),("simulacro.html",""),("ingles.html",""),("cont.html","#bCT1t1")):
        m.goto(f"file://{T}/{f}{h}"); m.wait_for_timeout(500)
        ov[f+h]=m.evaluate("document.documentElement.scrollWidth-window.innerWidth")
    R["desborde_movil_px"]=ov
    R["hosts_externos"]=sorted(ext)
    b.close()
print(json.dumps(R,ensure_ascii=False,indent=1))
