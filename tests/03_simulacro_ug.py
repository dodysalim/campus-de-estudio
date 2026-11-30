import os
import json
from playwright.sync_api import sync_playwright
T=os.environ["CAMPUS_DIR"]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1000,"height":800}); errs=[]
    pg.on("pageerror",lambda e:errs.append(str(e)[:120]))
    pg.goto(f"file://{T}/simulacro.html"); pg.wait_for_timeout(300)
    pg.get_by_text("Corto").click(); pg.wait_for_timeout(300)
    hdr=pg.inner_text(".exhead"); t0=pg.inner_text("#tm"); pg.wait_for_timeout(2300); t1=pg.inner_text("#tm")
    print("cabecera",hdr.replace("\n"," "),"| tiempo",t0,"->",t1)
    n=0
    while True:
        pg.locator(".opt").nth(n%4).click(); n+=1
        nx=pg.locator("#nx"); txt=nx.inner_text(); nx.click(); pg.wait_for_timeout(30)
        if "Terminar" in txt: break
    pg.wait_for_timeout(300)
    print("preguntas respondidas",n); print(pg.inner_text(".score").replace("\n"," ")[:200])
    print("filas por bloque",pg.locator(".rtable tbody tr").count(),"revisión",pg.locator(".tlist .quiz").count())
    print("errs",errs, "ls",pg.evaluate("Object.keys(localStorage)"))
    # distribución de materias en 80 preguntas
    pg.goto(f"file://{T}/simulacro.html"); pg.wait_for_timeout(200)
    print("bloques simulacro:",pg.evaluate("[...new Set(DATA.map(b=>b.subj))]"), pg.evaluate("DATA.length"))
    b.close()
