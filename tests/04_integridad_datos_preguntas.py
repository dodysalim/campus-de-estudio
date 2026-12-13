import os,json,collections
from playwright.sync_api import sync_playwright
T=os.environ["CAMPUS_DIR"]
pages=sorted(f for f in os.listdir(T) if f.endswith(".html") and "const DATA=" in open(os.path.join(T,f),encoding="utf-8").read())
JS="""()=>{const bad=[];let n=0,nej=0;for(const b of DATA)for(let i=0;i<b.topics.length;i++){const t=b.topics[i];n++;const id=b.label+'.'+(i+1);
 if(!t.q||t.q.length<8)bad.push([id,'pregunta vacía']);
 if(!Array.isArray(t.o)||t.o.length<2)bad.push([id,'opciones']);
 else{ if(!(Number.isInteger(t.a)&&t.a>=0&&t.a<t.o.length))bad.push([id,'indice a invalido',t.a]);
  if(new Set(t.o.map(x=>String(x).trim())).size<t.o.length)bad.push([id,'opciones repetidas',t.o]);
  if(t.o.some(x=>!String(x).trim()))bad.push([id,'opcion vacia']);}
 if(!t.why||t.why.length<5)bad.push([id,'sin explicación de respuesta']);
 if(!t.exp||t.exp.length<60)bad.push([id,'explicación corta',(t.exp||'').length]);
 if(!t.ex||t.ex.length<10)bad.push([id,'sin ejemplo']);
 if(!(t.ej&&t.ej.length))bad.push([id,'sin ejercicios']); else {for(const e of t.ej){nej++;if(!e[0]||!e[1]||String(e[1]).trim().length<1)bad.push([id,'ejercicio sin respuesta',e[0]])}}
 if(!t.s)bad.push([id,'sin explicado fácil']);
}
return {n,nej,bad}}"""
res={}
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    pg.route("**/fonts.googleapis.com/**", lambda r: r.abort())
    for f in pages:
        pg.goto(f"file://{T}/{f}"); pg.wait_for_timeout(100); res[f]=pg.evaluate(JS)
    b.close()
cnt=collections.Counter()
for f,r in res.items():
    c=collections.Counter(x[1] for x in r["bad"])
    print(f, r["n"],"temas",r["nej"],"ejercicios", dict(c) if c else "ok")
json.dump(res,open("informe_datos.json","w"),ensure_ascii=False)
