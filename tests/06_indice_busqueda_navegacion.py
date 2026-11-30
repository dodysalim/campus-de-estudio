import os
from playwright.sync_api import sync_playwright
T=os.environ["CAMPUS_DIR"]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1200,"height":900}); errs=[]
    pg.on("pageerror",lambda e:errs.append(str(e)[:100]))
    pg.goto(f"file://{T}/index.html"); pg.wait_for_timeout(500)
    print("inputs/selects index:",pg.locator("input,select").count(), pg.eval_on_selector_all("input,select","e=>e.map(x=>x.id||x.placeholder||x.type)"))
    print("facts matemáticas:",pg.evaluate("document.getElementById('f-matematicas')?.innerText"))
    for sel in pg.eval_on_selector_all("input[type=search],input.search,input[type=text]","e=>e.map(x=>x.id)"): print("buscador",sel)
    # navegación: click en curso, Continuar, búsqueda en curso
    pg.goto(f"file://{T}/ml.html"); pg.wait_for_timeout(300)
    pg.fill("#q","validación"); pg.wait_for_timeout(200); print("resultados búsqueda:",pg.locator("#res .trow").count())
    pg.locator("#res .trow").first.click(); pg.wait_for_timeout(300); print("abre tema:",pg.inner_text(".lesson h1"))
    pg.go_back(); pg.wait_for_timeout(200)
    pg.get_by_text("Continuar donde quedé").click(); pg.wait_for_timeout(300); print("continuar ->",pg.url.split('#')[-1])
    pg.goto(f"file://{T}/index.html"); pg.wait_for_timeout(300)
    # enlaces de la página principal a cada curso
    hs=pg.eval_on_selector_all("a.card","e=>e.map(x=>x.getAttribute('href'))")
    print("cursos enlazados:",len(hs),len(set(hs)))
    import os; print("sin archivo:",[h for h in hs if not os.path.exists(os.path.join(T,h.split('#')[0]))])
    print("errs",errs)
    b.close()
