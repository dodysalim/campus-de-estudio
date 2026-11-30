// Shared course runtime. PAGE, DATA and FIG are declared by each page data script.

const SKEY="study_"+PAGE.key;
const storedState=CampusStorage.getJson(SKEY,{});
let S=storedState&&typeof storedState==="object"&&!Array.isArray(storedState)?storedState:{ans:{}};
if(!S.ans||typeof S.ans!=="object"||Array.isArray(S.ans))S.ans={};
const save=()=>{
  const storedSummary=CampusStorage.getJson("study_summary",{});
  const all=storedSummary&&typeof storedSummary==="object"&&!Array.isArray(storedSummary)?storedSummary:{};
  const st=stats(allT());
  all[PAGE.key]={d:st.d,ok:st.ok,n:st.n,xp:S.xp||0,streak:S.streak||0,last:S.last||""};
  CampusStorage.setJson(SKEY,S);
  CampusStorage.setJson("study_summary",all);
};
const esc=s=>String(s??"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const key=(b,i)=>b.label+"-"+i;
const app=document.getElementById("app");
const col=b=>b.color;
const allT=()=>DATA.flatMap(b=>b.topics.map((t,i)=>({...t,b,i})));
function stats(list){const d=list.filter(x=>S.ans[key(x.b,x.i)]!==undefined),ok=d.filter(x=>S.ans[key(x.b,x.i)]===true);return{d:d.length,ok:ok.length,n:list.length}}
function go(h){location.hash=h}
window.addEventListener("hashchange",route);
function route(){const h=location.hash.slice(1);if(wexGuard()&&h!=="wexam"){history.replaceState(null,"","#wexam");return}scrollTo(0,0);clearInterval(window._tm);
  const lm=h.match(/^Lb([A-Za-z0-9]+)t(\d+)$/);if(lm){const lb=DATA.find(x=>x.label===lm[1]);if(lb&&lb.topics[+lm[2]])return lesson(lb,+lm[2])}
  const m=h.match(/^b([A-Za-z0-9]+)t(\d+)$/)||h.match(/^b([A-Za-z0-9]+)$/);
  if(m){const b=DATA.find(x=>x.label===m[1]);if(b){return m[2]!==undefined&&b.topics[+m[2]]?topic(b,+m[2]):block(b)}}
  if(h==="wexam")return wexSetup();
  if(h==="exam"||PAGE.examOnly)return examSetup();
  home()}
const HOME='<a class="back" href="index.html">← Menú principal</a>';
function home(){
  const A=allT(),s=stats(A);
  let h=`<div class="top">${HOME}</div><header class="hero" style="background:${PAGE.hero}">${PAGE.deco}<h1>${esc(PAGE.title)}</h1><p>${esc(PAGE.sub)}</p>
  <div class="stats"><div class="stat"><b>${A.length}</b><span>temas</span></div><div class="stat"><b>${s.d}</b><span>respondidos</span></div><div class="stat"><b>${s.d?Math.round(s.ok/s.d*100):0}%</b><span>aciertos</span></div><div class="stat"><b>${S.xp||0}</b><span>XP</span></div><div class="stat"><b>🔥 ${S.streak||0}</b><span>racha</span></div></div></header>
  <div class="cta">${PAGE.exam?`<button class="ctab" style="--c:${DATA[0].color}" onclick="go('exam')"><b>Simulacro de ${esc(PAGE.title)}</b><span>Preguntas al azar con tiempo y resultado por bloque.</span></button>`:""}
  <button class="ctab" style="--c:#b3261e" onclick="go('wexam')"><b>Examen escrito</b><span>Sin opciones: escribes tus respuestas, al azar y sin volver atrás.</span></button>
  <button class="ctab" style="--c:var(--gold)" onclick="nextTopic()"><b>Continuar donde quedé</b><span>Abre la siguiente lección sin completar.</span></button></div>
  <input class="search" id="q" placeholder="Buscar un tema…" aria-label="Buscar tema"><div id="res" class="tlist"></div>`;
  const groups=[...new Set(DATA.map(b=>b.grp))];
  for(const g of groups){const bs=DATA.filter(b=>b.grp===g);
    h+=`<section class="phase" style="--c:${bs[0].color}"><h2><i>${bs.length} bloque${bs.length>1?"s":""}</i>${esc(g)}</h2><p>${esc(bs[0].gdesc)}</p><div class="blocks">`;
    for(const b of bs){const st=stats(b.topics.map((t,i)=>({b,i})));
      h+=`<button class="blk" style="--c:${col(b)}" onclick="go('b${b.label}')"><span class="n">BLOQUE ${b.label}</span><h3>${esc(b.title)}</h3><span class="d">${esc(b.desc)}</span><span class="meta">${st.d}/${st.n} temas · ${st.d?Math.round(st.ok/st.d*100):0}% aciertos</span><span class="bar"><i style="width:${st.d/st.n*100}%"></i></span></button>`}
    h+=`</div></section>`}
  h+=`<div class="plan"><b>Cómo estudiar cada tema</b><ol><li>Lee <b>Explicado fácil</b>: la idea con ejemplos de la vida diaria.</li><li>Luego la explicación formal y copia las fórmulas en tu cuaderno.</li><li>Rehace el ejemplo resuelto sin mirar y resuelve los ejercicios.</li><li>Responde la pregunta tipo examen. Lo que falles queda en rojo para repasar.</li></ol></div>`;
  app.innerHTML=h;
  const q=document.getElementById("q"),res=document.getElementById("res");
  q.oninput=()=>{const v=q.value.trim().toLowerCase();if(v.length<2){res.innerHTML="";return}
    res.innerHTML=allT().filter(x=>(x.t+" "+x.exp+" "+x.s).toLowerCase().includes(v)).slice(0,10).map(x=>`<button class="trow" style="--c:${col(x.b)}" onclick="go('b${x.b.label}t${x.i}')"><span class="num">${x.b.label}</span><span class="tt">${esc(x.t)}</span></button>`).join("")||`<p class="meta">Sin resultados para «${esc(v)}».</p>`};
}
function nextTopic(){const x=allT().find(x=>S.ans[key(x.b,x.i)]===undefined);x?go(`Lb${x.b.label}t${x.i}`):(PAGE.exam?go("exam"):home())}
function block(b){
  const st=stats(b.topics.map((t,i)=>({b,i})));
  let h=`<div class="top"><button class="back" onclick="go('')">← ${esc(PAGE.title)}</button><span class="crumb">${esc(b.grp)}</span></div>
  <div class="bhead" style="--c:${col(b)}"><span class="tag UG">Bloque ${b.label}</span><h1>${esc(b.title)}</h1><p class="meta">${esc(b.desc)} · ${st.d}/${st.n} respondidos · ${st.d?Math.round(st.ok/st.d*100):0}% aciertos</p>
  <div class="acts"><button class="btn" onclick="go('Lb${b.label}t0')">▶ Empezar lecciones</button><button class="btn ghost" onclick="go('b${b.label}t0')">Leer el bloque</button><button class="btn ghost" onclick="blockQuiz('${b.label}')">Quiz del bloque (${b.topics.length} preguntas)</button></div></div><div class="tlist">`;
  b.topics.forEach((t,i)=>{const a=S.ans[key(b,i)];h+=`<button class="trow ${a===true?"done":a===false?"miss":""}" style="--c:${col(b)}" onclick="go('b${b.label}t${i}')"><span class="num">${i+1}</span><span class="tt">${esc(t.t)}</span><span class="stars">${"⭐".repeat(S.lessons[key(b,i)]||0)}</span><span class="tag ${t.tag}">${TGS(t)}</span></button>`});
  app.innerHTML=h+`</div>`}
function fmtF(f,fh){return f.split(" · ").map((x,i)=>fh&&fh[i]?`<div class="fm">${fh[i]}</div>`:`<div class="fp">${esc(x)}</div>`).join("")}
function exBlock(t,ex){ex=ex??t.ex;const x=t.exh;if(x&&x.c!=null){return `<div class="codecard"><div class="cch"><i></i><i></i><i></i><span>Código</span></div><pre class="hlc"><code>${x.c}</code></pre></div>`+(x.o!=null&&x.o!==""?`<div class="outcard"><div class="och">▶ Resultado</div><pre>${esc(x.o)}</pre></div>`:"")}return `<div class="example ${isCode(ex)?"code":""}">${esc(ex)}</div>`}
function isCode(s){return /\n|def |SELECT|import |=\s*SUM|class |FROM /.test(s)}
const WPC={};
async function wpGet(title){if(WPC[title]!==undefined)return WPC[title];
  try{const r=await fetch("https://es.wikipedia.org/api/rest_v1/page/summary/"+encodeURIComponent(title.replace(/ /g,"_")),{headers:{Accept:"application/json"}});if(!r.ok)throw 0;const j=await r.json();const src=j.thumbnail&&j.thumbnail.source;
    WPC[title]=src?{src:src.replace(/\/(\d+)px-/,"/640px-"),orig:src,title:j.title||title,desc:j.description||"",url:(j.content_urls&&j.content_urls.desktop&&j.content_urls.desktop.page)||("https://es.wikipedia.org/wiki/"+encodeURIComponent(title))}:null}catch(e){WPC[title]=null}
  return WPC[title]}
async function loadWp(list){const box=document.getElementById("wpbox"),grid=document.getElementById("wpgrid");if(!box||!grid)return;
  const res=await Promise.all(list.map(wpGet));let n=0;
  res.forEach(x=>{if(!x)return;n++;const f=document.createElement("figure");f.className="wpfig";
    f.innerHTML=`<a href="${esc(x.url)}" target="_blank" rel="noopener"><img loading="lazy" alt="${esc(x.title)}" src="${esc(x.src)}"></a><figcaption><b>${esc(x.title)}</b>${x.desc?` · ${esc(x.desc)}`:""}</figcaption>`;
    const im=f.querySelector("img");im.onerror=()=>{if(im.src!==x.orig){im.src=x.orig}else f.remove()};grid.appendChild(f)});
  if(n)box.hidden=false}
function topic(b,i){
  const t=b.topics[i],k=key(b,i),a=S.ans[k];
  let h=`<div class="top"><button class="back" onclick="go('b${b.label}')">← Bloque ${b.label}</button><span class="crumb">${esc(b.title)} · tema ${i+1} de ${b.topics.length}</span></div>
  <article class="lesson" style="--c:${col(b)}"><span class="tag ${t.tag}">${TG(t)}</span><h1>${esc(t.t)}</h1><button class="btn big lessonbtn" onclick="go('Lb${b.label}t${i}')">▶ Empezar lección interactiva ${"⭐".repeat(S.lessons[k]||0)}</button>`;
  if(t.s)h+=`<div class="easy"><div class="easyh">Explicado fácil</div><p>${esc(t.s)}</p></div>`;
  h+=t.cap?`<div class="sec"><h3>Desarrollo</h3><div class="capw">${t.cap}</div></div>`:`<div class="sec"><h3>Explicación completa</h3><p class="exp">${esc(t.exp)}</p></div>`;
  if(t.f)h+=`<div class="sec"><h3>${LB.f||"Fórmulas y reglas clave"}</h3><div class="formula">${fmtF(t.f,t.fh)}</div></div>`;
  if(t.g&&FIG[t.g])h+=`<div class="sec"><h3>Gráfico</h3><div class="figure">${FIG[t.g]}</div></div>`;
  if(t.wp&&t.wp.length)h+=`<div class="sec" id="wpbox" hidden><h3>Imágenes reales</h3><div class="wpgrid" id="wpgrid"></div><p class="wpsrc">Fotos de Wikipedia / Wikimedia Commons (uso libre). Toca una imagen para ver su artículo y licencia. Se cargan por internet.</p></div>`;
  h+=`<div class="sec"><h3>${LB.e||"Ejemplo resuelto"}</h3>${exBlock(t)}</div>`;
  if(t.ej&&t.ej.length)h+=`<div class="sec"><h3>Ejercicios para practicar</h3><ol class="ejs">${t.ej.map(([q,r])=>`<li>${esc(q)} <details><summary>Ver respuesta</summary>${esc(r)}</details></li>`).join("")}</ol></div>`;
  h+=`<div class="quiz"><div class="q">${LB.q||"Pregunta tipo examen"}: ${esc(t.q)}</div><div class="opts">${t.o.map((o,j)=>`<button class="opt" data-j="${j}">${String.fromCharCode(65+j)}) ${esc(o)}</button>`).join("")}</div><div id="why"></div></div>`;
  const nb=DATA[DATA.indexOf(b)+1],prev=i>0?`b${b.label}t${i-1}`:null,next=i<b.topics.length-1?`b${b.label}t${i+1}`:(nb?`b${nb.label}t0`:"");
  h+=`<div class="nav">${prev?`<button class="btn ghost" onclick="go('${prev}')">← Anterior</button>`:"<span></span>"}<button class="btn" onclick="go('${next}')">${i<b.topics.length-1?"Siguiente tema →":nb?"Siguiente bloque →":"Volver al inicio"}</button></div></article>`;
  app.innerHTML=h;
  if(t.wp&&t.wp.length)loadWp(t.wp);
  const show=(j)=>{document.querySelectorAll(".opt").forEach((x,n)=>{x.disabled=true;if(n===t.a)x.classList.add("ok");else if(n===j)x.classList.add("ko")});
    const ok=j===t.a;document.getElementById("why").innerHTML=`<div class="why ${ok?"ok":"ko"}">${ok?"¡Correcto!":"Respuesta correcta: "+String.fromCharCode(65+t.a)+"."} ${esc(t.why)}</div>`};
  document.querySelector(".opts").onclick=e=>{const o=e.target.closest(".opt");if(!o||o.disabled)return;const j=+o.dataset.j;S.ans[k]=j===t.a;save();show(j)};
  if(a!==undefined)document.getElementById("why").innerHTML=`<p class="meta">Ya respondiste este tema (${a?"acertaste":"fallaste"}). Puedes volver a intentarlo.</p>`;
}
const shuf=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
function blockQuiz(l){const b=DATA.find(x=>x.label===l);runExam(shuf(b.topics.map((t,i)=>({...t,b,i}))),0,`Quiz · Bloque ${b.label}`,col(b))}
function examSetup(){
  const c=DATA[0].color;
  app.innerHTML=`<div class="top">${PAGE.examOnly?HOME:`<button class="back" onclick="go('')">← ${esc(PAGE.title)}</button>`}</div><div class="exam" style="--c:${c}"><h1 style="font-size:1.6rem">${PAGE.examOnly?"Simulacro de examen UG":"Simulacro de "+esc(PAGE.title)}</h1>
  <p>${PAGE.examOnly?"Preguntas al azar de Matemáticas, Física y Lenguaje, como en el examen de admisión.":"Preguntas al azar de todos los bloques de "+esc(PAGE.title)+"."} Las respuestas se muestran al terminar, con tu nota y tu rendimiento por bloque.</p>
  <div class="acts" style="display:flex;gap:8px;flex-wrap:wrap"><button class="btn" onclick="startExam(20,25)">Corto · 20 preguntas · 25 min</button><button class="btn" onclick="startExam(40,50)">Estándar · 40 preguntas · 50 min</button><button class="btn ghost" onclick="startExam(80,100)">Largo · 80 preguntas · 100 min</button></div></div>`}
function startExam(n,min){let pool;
  if(PAGE.examOnly){const by=s=>shuf(allT().filter(x=>x.b.subj===s));const m=by("matematicas"),f=by("fisica"),l=by("lenguaje");pool=[];let i=0;while(pool.length<n){pool.push(m[i%m.length]);if(pool.length<n&&i%2===0)pool.push(f[(i/2|0)%f.length]);if(pool.length<n&&i%2===1)pool.push(l[(i/2|0)%l.length]);i++}pool=shuf(pool)}
  else{const p=shuf(allT());pool=[];while(pool.length<n)pool.push(...p);pool=pool.slice(0,n)}
  runExam(pool,min*60,PAGE.examOnly?"Simulacro UG":"Simulacro de "+PAGE.title,DATA[0].color)}
function runExam(qs,secs,title,c){
  const r=new Array(qs.length).fill(null);let i=0,left=secs;
  const draw=()=>{const t=qs[i];
    app.innerHTML=`<div class="exam" style="--c:${c}"><div class="exhead"><b>${esc(title)} · ${i+1}/${qs.length}</b>${secs?`<span class="timer" id="tm"></span>`:""}</div><span class="bar" style="display:block"><i style="width:${i/qs.length*100}%"></i></span>
    <p class="meta" style="margin-top:10px">Bloque ${t.b.label}: ${esc(t.b.title)}</p><div class="q" style="font-weight:700;font-size:1.1rem;margin-bottom:12px">${esc(t.q)}</div>
    <div class="opts">${t.o.map((o,j)=>`<button class="opt" data-j="${j}" style="${r[i]===j?"border-color:var(--c);background:var(--soft)":""}">${String.fromCharCode(65+j)}) ${esc(o)}</button>`).join("")}</div>
    <div class="nav"><button class="btn ghost" ${i?"":"disabled"} id="pv">← Anterior</button><button class="btn" id="nx">${i<qs.length-1?"Siguiente →":"Terminar y ver nota"}</button></div></div>`;
    document.querySelector(".opts").onclick=e=>{const o=e.target.closest(".opt");if(!o)return;r[i]=+o.dataset.j;draw()};
    document.getElementById("pv").onclick=()=>{if(i){i--;draw()}};
    document.getElementById("nx").onclick=()=>{if(i<qs.length-1){i++;draw()}else finish()};tick()};
  const tick=()=>{const el=document.getElementById("tm");if(el)el.textContent=`${String(left/60|0).padStart(2,"0")}:${String(left%60).padStart(2,"0")}`};
  if(secs){clearInterval(window._tm);window._tm=setInterval(()=>{left--;tick();if(left<=0)finish()},1000)}
  const finish=()=>{clearInterval(window._tm);let ok=0;const by={};
    qs.forEach((t,j)=>{const g=r[j]===t.a;if(g)ok++;S.ans[key(t.b,t.i)]=g;const k=t.b.label;by[k]=by[k]||{n:0,ok:0,t:t.b.title};by[k].n++;if(g)by[k].ok++});save();
    const nota=(ok/qs.length*10).toFixed(1);
    app.innerHTML=`<div class="exam" style="--c:${c}"><div class="score"><div class="meta">${esc(title)}</div><div class="big">${nota}/10</div><p>${ok} de ${qs.length} correctas. ${nota>=7?"¡Muy bien! Mantén el ritmo.":"Repasa los bloques con menor porcentaje."}</p></div>
    <table class="rtable"><thead><tr><th>Bloque</th><th>Aciertos</th></tr></thead><tbody>${Object.entries(by).sort((a,b)=>a[1].ok/a[1].n-b[1].ok/b[1].n).map(([k,v])=>`<tr><td>${k}. ${esc(v.t)}</td><td>${v.ok}/${v.n} (${Math.round(v.ok/v.n*100)}%)</td></tr>`).join("")}</tbody></table>
    <h3 style="margin-top:20px;font-size:1.05rem">Revisión de respuestas</h3><div class="tlist">${qs.map((t,j)=>`<div class="quiz" style="margin-top:0"><div class="q">${j+1}. ${esc(t.q)}</div><div class="why ${r[j]===t.a?"ok":"ko"}">${r[j]===null?"Sin responder. ":r[j]===t.a?"Correcta. ":"Elegiste "+String.fromCharCode(65+r[j])+". "}Correcta: ${String.fromCharCode(65+t.a)}) ${esc(t.o[t.a])}. ${esc(t.why)}</div></div>`).join("")}</div>
    <div class="nav"><a class="btn ghost" href="index.html" style="text-decoration:none">Menú principal</a><button class="btn" onclick="route()">Otro intento</button></div></div>`;scrollTo(0,0)};
  draw()}
/* ===== Examen escrito: sin opciones, al azar y sin volver atrás ===== */
const WSTOP=new Set("el la los las un una unos unas de del al a en y o u que se por con para es son su sus lo le les como mas muy no si ni sobre entre sin cada este esta estos estas ese esa eso hay ser tiene tienen the of and to is in".split(" "));
const wNorm=s=>String(s==null?"":s).toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g,"").replace(/[−–—]/g,"-").replace(/[·×]/g,"*").replace(/²/g,"2").replace(/³/g,"3").replace(/\s+/g," ").trim();
const wNums=s=>(wNorm(s).replace(/(\d)[  ](?=\d{3}\b)/g,"$1").match(/-?\d+(?:[.,]\d+)?/g)||[]).map(x=>String(parseFloat(x.replace(",","."))));
const wToks=s=>wNorm(s).replace(/-?\d+(?:[.,]\d+)?/g," ").replace(/[^a-zñ\s]/g," ").split(/\s+/).filter(w=>w.length>=3&&!WSTOP.has(w)).map(w=>w.slice(0,5));
function wGrade(user,exp){
  const u=wNorm(user);if(!u)return false;
  const e=wNorm(exp);
  if(u===e)return true;
  const cp=x=>x.replace(/[\s.,;:\u00bf?\u00a1!\u00ab\u00bb"\u201c\u201d'`]/g,"");
  if(cp(u)&&cp(u)===cp(e))return true;
  /* respuestas que empiezan con sí / no deben coincidir */
  const yn=x=>{const m=x.match(/^(si|no)\b/);return m?m[1]:null};
  const ye=yn(e),yu=yn(u);if(ye&&yu&&ye!==yu)return false;if(ye&&!yu&&!/\b(si|no)\b/.test(u)&&wToks(exp).length<=1)return false;
  const ne=wNums(exp),nu=wNums(user);
  const te=wToks(exp),tu=new Set(wToks(user));
  const rem0=x=>wNorm(x).replace(/-?\d+(?:[.,]\d+)?/g,"").replace(/[\s.,;:=()]/g,"");
  if(!te.length){const a1=ne.slice().sort().join("|"),a2=nu.slice().sort().join("|");return a1===a2&&rem0(exp)===rem0(user)}
  if(ne.length){const bag=nu.slice();for(const n of ne){const k=bag.indexOf(n);if(k<0)return false;bag.splice(k,1)}
    const rem=x=>wNorm(x).replace(/-?\d+(?:[.,]\d+)?/g,"").replace(/[\s.,;:=]/g,"");
    const re=rem(exp);if(re&&re.length<=8&&!rem(user).includes(re))return false;
    if(te.length<=2)return true}
  if(!te.length)return ne.length>0;
  let hit=0;for(const t of te)if(tu.has(t))hit++;
  const need=te.length<=2?1:te.length===3?0.66:0.6;
  if(hit/te.length<need)return false;
  if(tu.size>te.length*4+8&&hit/te.length<0.9)return false;
  return true;
}
function wPool(){
  const out=[];
  for(const b of DATA)b.topics.forEach((t,i)=>{
    for(const e of (t.ej||[]))if(e&&e[0]&&e[1]!=null&&String(e[1]).trim())out.push({q:String(e[0]),a:String(e[1]),b,i,t:t.t});
    const ans=t.o&&t.o[t.a];
    if(ans&&String(ans).length<=40&&!/siguiente|opciones|cu[aá]l de|todas|ninguna/i.test(t.q+" "+ans)&&!/^(¿)?(cu[aá]les?|qu[eé]) (de )?(estas|estos)/i.test(t.q))
      out.push({q:t.q,a:String(ans),why:t.why,b,i,t:t.t});
  });
  return out;
}
let _wex=null;
function wexSetup(){
  const c=DATA[0].color,P=wPool(),tot=P.length;
  const ns=[10,20,30].filter(n=>n<=tot);if(!ns.length)ns.push(tot);
  app.innerHTML=`<div class="top"><button class="back" onclick="go('')">← ${esc(PAGE.title)}</button></div><div class="exam" style="--c:${c}"><h1 style="font-size:1.6rem">Examen escrito · ${esc(PAGE.title)}</h1>
  <p>Preguntas <b>al azar</b>, <b>sin opciones</b>: escribe tu respuesta con tus palabras. <b>No se puede volver atrás</b>: después de responder ves si acertaste y la respuesta correcta, y sigues. Se aceptan mayúsculas o minúsculas, con o sin tildes. Banco: ${tot} preguntas.</p>
  <div class="acts" style="display:flex;gap:8px;flex-wrap:wrap">${ns.map(n=>`<button class="btn" onclick="wexStart(${n})">${n} preguntas</button>`).join("")}</div></div>`}
function wexStart(n,list){
  const base=list||shuf(wPool());
  const qs=base.slice(0,n);
  _wex={qs,i:0,r:[],c:DATA[0].color,fb:false,quit:false};
  history.replaceState(null,"",location.href);
  wexDraw()}
function wexGuard(){return !!_wex&&_wex.i<_wex.qs.length&&!_wex.done}
window.addEventListener("beforeunload",e=>{if(wexGuard()){e.preventDefault();e.returnValue=""}});
function wexDraw(){
  const X=_wex,t=X.qs[X.i],c=X.c;
  app.innerHTML=`<div class="exam" style="--c:${c}"><div class="exhead"><b>Examen escrito · ${X.i+1}/${X.qs.length}</b><button class="btn ghost" id="wq" style="padding:6px 10px;font-size:.85rem">Abandonar</button></div><span class="bar" style="display:block"><i style="width:${X.i/X.qs.length*100}%"></i></span>
  <p class="meta" style="margin-top:10px">Bloque ${esc(t.b.label)}: ${esc(t.b.title)}</p><div class="q" style="font-weight:700;font-size:1.15rem;margin-bottom:12px">${esc(t.q)}</div>
  <textarea id="wa" rows="2" autocomplete="off" autocapitalize="none" spellcheck="false" placeholder="Escribe tu respuesta…" aria-label="Tu respuesta" style="width:100%;font:inherit;font-size:1.05rem;padding:12px;border:2px solid var(--line);border-radius:12px;background:var(--card);color:inherit;resize:vertical"></textarea>
  <div id="wf"></div><div class="nav"><span></span><button class="btn" id="wb">Responder</button></div><div id="wc"></div></div>`;
  const ta=document.getElementById("wa"),btn=document.getElementById("wb");ta.focus();
  ta.onkeydown=e=>{if(e.key==="Enter"&&!e.shiftKey){e.preventDefault();btn.click()}};
  document.getElementById("wq").onclick=()=>{document.getElementById("wc").innerHTML=`<p class="meta" style="margin-top:14px">¿Abandonar? Las preguntas sin responder cuentan como incorrectas.</p><div class="acts" style="display:flex;gap:8px"><button class="btn ghost" id="wy">Sí, abandonar</button><button class="btn" id="wn">Seguir</button></div>`;
    document.getElementById("wn").onclick=()=>{document.getElementById("wc").innerHTML=""};
    document.getElementById("wy").onclick=()=>{X.quit=true;wexEnd()}};
  btn.onclick=()=>{
    if(!X.fb){
      const v=ta.value.trim();if(!v){ta.focus();return}
      const ok=wGrade(v,t.a);X.r[X.i]={u:v,ok,self:false};X.fb=true;ta.readOnly=true;
      document.getElementById("wf").innerHTML=`<div class="why ${ok?"ok":"ko"}" style="margin-top:12px"><b>${ok?"✔ Correcto":"✘ Incorrecto"}</b>. Respuesta correcta: <b>${esc(t.a)}</b>${t.why?"<br>"+esc(t.why):""}</div>${ok?"":`<button class="btn ghost" id="ws" style="margin-top:8px;font-size:.85rem">Mi respuesta también era correcta</button>`}`;
      const sb=document.getElementById("ws");if(sb)sb.onclick=()=>{X.r[X.i].ok=true;X.r[X.i].self=true;document.getElementById("wf").firstChild.className="why ok";document.getElementById("wf").firstChild.firstChild.textContent="✔ Marcada como correcta";sb.remove()};
      btn.textContent=X.i<X.qs.length-1?"Siguiente →":"Terminar y ver nota";
    }else{X.fb=false;X.i++;if(X.i<X.qs.length)wexDraw();else wexEnd()}
  }}
function wexEnd(){
  const X=_wex;X.done=true;const qs=X.qs;let ok=0;const by={},miss=[];
  qs.forEach((t,j)=>{const r=X.r[j],g=!!(r&&r.ok);if(g)ok++;else miss.push(t);const k=t.b.label;by[k]=by[k]||{n:0,ok:0,t:t.b.title};by[k].n++;if(g)by[k].ok++});
  S.wex=S.wex||{n:0,ok:0,runs:0};S.wex.n+=qs.length;S.wex.ok+=ok;S.wex.runs++;save();
  const nota=(ok/qs.length*10).toFixed(1);
  app.innerHTML=`<div class="exam" style="--c:${X.c}"><div class="score"><div class="meta">Examen escrito · ${esc(PAGE.title)}</div><div class="big">${nota}/10</div><p>${ok} de ${qs.length} correctas${X.quit?" (abandonado)":""}. ${nota>=7?"¡Muy bien! Mantén el ritmo.":"Repasa los bloques con menor porcentaje."}</p></div>
  <table class="rtable"><thead><tr><th>Bloque</th><th>Aciertos</th></tr></thead><tbody>${Object.entries(by).sort((a,b)=>a[1].ok/a[1].n-b[1].ok/b[1].n).map(([k,v])=>`<tr><td>${esc(k)}. ${esc(v.t)}</td><td>${v.ok}/${v.n} (${Math.round(v.ok/v.n*100)}%)</td></tr>`).join("")}</tbody></table>
  <h3 style="margin-top:20px;font-size:1.05rem">Revisión</h3><div class="tlist">${qs.map((t,j)=>{const r=X.r[j];return `<div class="quiz" style="margin-top:0"><div class="q">${j+1}. ${esc(t.q)}</div><div class="why ${r&&r.ok?"ok":"ko"}">${r?(r.ok?(r.self?"Marcada como correcta. ":"Correcta. "):"Escribiste: «"+esc(r.u)+"». "):"Sin responder. "}Respuesta: ${esc(t.a)}${t.why?". "+esc(t.why):""}</div></div>`}).join("")}</div>
  <div class="nav"><a class="btn ghost" href="index.html" style="text-decoration:none">Menú principal</a>${miss.length?`<button class="btn ghost" onclick="wexStart(${miss.length},shuf(_wex.qs.filter((t,j)=>!(_wex.r[j]&&_wex.r[j].ok))))">Repetir los ${miss.length} que fallé</button>`:""}<button class="btn" onclick="wexSetup()">Otro examen</button></div></div>`;scrollTo(0,0)}

/* ===== Lecciones tipo Duolingo ===== */
S.xp=S.xp||0;S.lessons=S.lessons||{};S.streak=S.streak||0;S.last=S.last||"";
const today=()=>new Date().toISOString().slice(0,10);
function bumpStreak(){const t=today();if(S.last===t)return;const y=new Date(Date.now()-864e5).toISOString().slice(0,10);S.streak=S.last===y?S.streak+1:1;S.last=t}
const firstSent=s=>{const m=String(s).match(/^.*?[.!?](\s|$)/);return (m?m[0]:s).trim()};
function speak(txt){try{const u=new SpeechSynthesisUtterance(txt);u.lang="es-ES";const v=speechSynthesis.getVoices().find(v=>/^es/i.test(v.lang));if(v)u.voice=v;speechSynthesis.cancel();speechSynthesis.speak(u)}catch(e){}}
function mkChallenge(q,right,pool,note){const wrong=shuf(pool.filter(x=>x&&x!==right)).slice(0,3);if(wrong.length<2)return null;const o=shuf([right,...wrong]);return{type:"mc",q,o,a:o.indexOf(right),why:note||""}}
function buildLesson(b,i){
  const t=b.topics[i],steps=[],ch=[];
  if(t.s)steps.push({type:"info",h:"Explicado fácil",cls:"easy",txt:t.s});
  steps.push({type:"info",h:"La idea completa",txt:t.exp});
  if(t.f)steps.push({type:"formula",h:LB.f||"Fórmulas y reglas",txt:t.f,fh:t.fh});
  if(t.g&&FIG[t.g])steps.push({type:"fig",h:"Mira el gráfico",g:t.g});
  steps.push({type:"ex",h:LB.e||"Ejemplo resuelto",txt:t.ex});
  const others=b.topics.filter((x,j)=>j!==i);
  const ansPool=others.flatMap(x=>x.ej.map(e=>e[1]));
  shuf(t.ej).slice(0,2).forEach(([q,r])=>{const c=mkChallenge(q,r,ansPool,"Respuesta: "+r);if(c)ch.push(c)});
  const def=firstSent(t.exp);const c1=mkChallenge("¿Cuál frase describe mejor «"+t.t+"»?",def,others.map(x=>firstSent(x.exp)),"");if(c1){c1.why="Es la idea central del tema.";ch.push(c1)}
  if(t.f){const fp=t.f.split(" · ");const pick=fp[Math.random()*fp.length|0];const c2=mkChallenge("¿Qué fórmula o regla pertenece a «"+t.t+"»?",pick,others.flatMap(x=>x.f?x.f.split(" · "):[]),"Está en las fórmulas del tema.");if(c2)ch.push(c2)}
  ch.push({type:"mc",q:t.q,o:t.o,a:t.a,why:t.why,exam:true});
  return{steps,ch}
}
function lesson(b,i){
  const t=b.topics[i],L=buildLesson(b,i),k=key(b,i);
  const queue=[...L.steps,...L.ch];let p=0,hearts=5,miss=0,xp=0,ex1=null;const retried=new Set();
  const total=queue.length;
  const bar=()=>`<div class="lhead"><button class="lx" onclick="go('b${b.label}t${i}')" aria-label="Salir">✕</button><span class="lbar"><i style="width:${Math.min(100,p/queue.length*100)}%"></i></span><span class="hearts" aria-label="Vidas">❤ ${hearts}</span></div>`;
  const draw=()=>{
    if(p>=queue.length)return end();
    const s=queue[p];
    if(s.type!=="mc"){
      let body="";
      if(s.type==="formula")body=`<div class="formula">${fmtF(s.txt,s.fh)}</div>`;
      else if(s.type==="fig")body=`<div class="figure">${FIG[s.g]}</div>`;
      else if(s.type==="ex")body=exBlock(t,s.txt);
      else body=`<p class="exp ${s.cls||""}">${esc(s.txt)}</p>`;
      app.innerHTML=`<div class="lsn" style="--c:${col(b)}">${bar()}<h2 class="lh">${esc(s.h)}</h2><p class="meta">${esc(t.t)}</p>${s.type==="info"?`<button class="spk" id="sp">🔊 Escuchar</button>`:""}${body}<div class="lfoot"><button class="btn big" id="go">Continuar</button></div></div>`;
      const sp=document.getElementById("sp");if(sp)sp.onclick=()=>speak(s.txt);
      document.getElementById("go").onclick=()=>{p++;draw()};return}
    app.innerHTML=`<div class="lsn" style="--c:${col(b)}">${bar()}<h2 class="lh">${s.exam?(LB.q||"Pregunta tipo examen"):"Practica"}</h2><div class="q lq">${esc(s.q)}</div><div class="opts">${s.o.map((o,j)=>`<button class="opt" data-j="${j}">${esc(o)}</button>`).join("")}</div><div id="fb"></div><div class="lfoot"><button class="btn big" id="go" disabled>Comprobar</button></div></div>`;
    let sel=-1,done=false;const go=document.getElementById("go");
    document.querySelector(".opts").onclick=e=>{const o=e.target.closest(".opt");if(!o||done)return;sel=+o.dataset.j;document.querySelectorAll(".opt").forEach(x=>x.classList.remove("sel"));o.classList.add("sel");go.disabled=false};
    go.onclick=()=>{
      if(!done){done=true;const ok=sel===s.a;
        document.querySelectorAll(".opt").forEach((x,n)=>{x.disabled=true;if(n===s.a)x.classList.add("ok");else if(n===sel)x.classList.add("ko")});
        if(s.exam&&ex1===null)ex1=ok;
        if(ok){xp+=10;document.getElementById("fb").innerHTML=`<div class="why ok">¡Correcto! +10 XP ${esc(s.why||"")}</div>`}
        else{hearts--;miss++;document.getElementById("fb").innerHTML=`<div class="why ko">Casi. La respuesta correcta es: <b>${esc(s.o[s.a])}</b>. ${esc(s.why||"")}</div>`;if(!retried.has(s)){retried.add(s);queue.push(s)}}
        document.querySelector(".hearts").textContent="❤ "+Math.max(hearts,0);
        go.textContent=hearts<=0?"Sin vidas":"Continuar";go.disabled=false;return}
      if(hearts<=0)return outHearts();p++;draw()};
  };
  const outHearts=()=>{app.innerHTML=`<div class="lsn" style="--c:${col(b)}"><div class="endc"><div class="bigem">💔</div><h2>Te quedaste sin vidas</h2><p>No pasa nada: repasa la explicación y vuelve a intentarlo.</p><div class="nav"><button class="btn ghost" onclick="go('b${b.label}t${i}')">Repasar el tema</button><button class="btn" onclick="lesson(DATA.find(x=>x.label==='${b.label}'),${i})">Reintentar</button></div></div></div>`;scrollTo(0,0)};
  const end=()=>{
    const stars=miss===0?3:miss<=2?2:1;xp+=15;
    S.xp+=xp;bumpStreak();S.lessons[k]=Math.max(S.lessons[k]||0,stars);S.ans[k]=ex1===true;save();
    const nx=i<b.topics.length-1?`Lb${b.label}t${i+1}`:"b"+b.label;
    app.innerHTML=`<div class="lsn" style="--c:${col(b)}"><div class="endc"><div class="bigem">${"⭐".repeat(stars)}</div><h2>¡Lección completada!</h2><p>${esc(t.t)}</p><div class="stats2"><div><b>+${xp}</b><span>XP</span></div><div><b>${S.streak}</b><span>días de racha</span></div><div><b>${miss}</b><span>errores</span></div></div><div class="nav"><button class="btn ghost" onclick="go('b${b.label}')">Ver bloque</button><button class="btn" onclick="go('${nx}')">Siguiente lección →</button></div></div></div>`;scrollTo(0,0)};
  draw();
}

route();
