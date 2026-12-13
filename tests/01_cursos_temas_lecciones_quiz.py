import re,os,json,sys,glob
from playwright.sync_api import sync_playwright
T=os.path.abspath(sys.argv[1]); OUT=sys.argv[2]
pages=sorted(f for f in os.listdir(T) if f.endswith(".html") and "const DATA=" in open(os.path.join(T,f),encoding="utf-8").read())
JS="""
async()=>{
 const tick=()=>new Promise(r=>setTimeout(r,0)); const bad=[]; let nt=0, nl=0, nq=0;
 for(const b of DATA){ for(let i=0;i<b.topics.length;i++){
   nt++; location.hash='b'+b.label+'t'+i; await tick();
   const el=document.querySelector('.lesson'); const tx=el?el.innerText:'';
   if(!el||tx.length<150) {bad.push(['vacio',b.label,i,tx.length]);continue}
   if(/undefined|NaN|\\[object|@@M|@@C|\\$\\$/.test(tx)) bad.push(['texto-raro',b.label,i,(tx.match(/.{20}(undefined|NaN|\\[object|@@M|@@C|\\$\\$).{20}/)||[''])[0]]);
   if(el.querySelectorAll('.katex-error').length) bad.push(['katex-error',b.label,i]);
   const opts=document.querySelectorAll('.quiz .opt'); if(opts.length){nq++; opts[0].click(); await tick(); if(!document.querySelector('#why .why')) bad.push(['quiz-sin-feedback',b.label,i]);}
   else bad.push(['sin-quiz',b.label,i]);
   // lección completa
   location.hash='Lb'+b.label+'t'+i; await tick(); nl++;
   let guard=0, done=false;
   while(guard++<80){
     const go=document.getElementById('go'); const end=document.querySelector('.endc');
     if(end){done=true;break}
     if(!go){bad.push(['leccion-sin-boton',b.label,i]);break}
     const o=document.querySelectorAll('.opt'); if(o.length&&!o[0].disabled&&!document.querySelector('.opt.sel')){o[0].click();await tick()}
     if(go.disabled){ if(o.length){o[0].click();await tick()} }
     go.click(); await tick();
   }
   if(!done) bad.push(['leccion-no-termina',b.label,i,guard]);
 }}
 return {nt,nl,nq,bad};
}
"""
rep={}
with sync_playwright() as p:
    b=p.chromium.launch()
    for f in pages:
        ctx=b.new_context(viewport={"width":1100,"height":800}); pg=ctx.new_page(); pg.route("**/fonts.googleapis.com/**", lambda r: r.abort()); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)[:150]))
        pg.goto(f"file://{T}/{f}"); pg.wait_for_timeout(300)
        try: r=pg.evaluate(JS)
        except Exception as e: r={"nt":0,"bad":[["EXC",str(e)[:200]]]}
        r["errs"]=errs[:3]; rep[f]=r
        print(f, r.get("nt"), "malos:",len(r["bad"]), "errs:",len(errs), flush=True)
        ctx.close()
    b.close()
json.dump(rep,open(OUT,"w"),ensure_ascii=False,indent=1)
