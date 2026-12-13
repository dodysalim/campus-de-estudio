#!/usr/bin/env python3
"""Genera los libros PDF del Campus de Estudio (edición 2) a partir de los datos de cada curso.

Uso: python build_books.py <clave> [<clave> ...] | --all
Lee web/<clave>.html (PAGE y FIG) y escribe out/<Libro_...>.pdf con WeasyPrint.
"""
import base64, html, json, math, re, sys, time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
WEB = REPO / 'web'
HERE = Path(__file__).resolve().parent
OUT = HERE / 'out'
SITE = 'https://dodysalim.github.io/campus-de-estudio/web/'


def katex_css():
    """Reglas KaTeX del sitio (course.css), con las fuentes en ruta absoluta para WeasyPrint."""
    css = (WEB / 'assets/css/course.css').read_text(encoding='utf-8')
    fonts = (WEB / 'assets/fonts/katex_fonts').resolve().as_uri() + '/'
    rules, depth, start = [], 0, 0
    for i, ch in enumerate(css):
        if ch == '{':
            depth += 1
        elif ch == '}':
            depth -= 1
            if depth == 0:
                r = css[start:i + 1]
                start = i + 1
                if 'katex' in r.lower():
                    rules.append(r.strip().replace('url(../fonts/katex_fonts/', 'url(' + fonts))
    return '\n'.join(rules)

def E(x):
    return html.escape("" if x is None else str(x))

DD_MARK = ('<svg class="ddm" viewBox="0 0 48 48"><rect width="48" height="48" rx="12" fill="#0e1a44"/>'
           '<path d="M9 11h9.5a13 13 0 0 1 0 26H9z" fill="#f7e463"/>'
           '<path d="M20.5 13.2h6.3a10.8 10.8 0 0 1 0 21.6h-6.3z" fill="none" stroke="#4fc1c6" stroke-width="3.4"/></svg>')

ANIMO = [
    'Cada tema que dominas se suma al siguiente. Vas construyendo algo sólido.',
    'No hace falta entenderlo todo a la primera: volver a leer también es avanzar.',
    'Equivocarte en un ejercicio te muestra exactamente qué repasar. Es información, no un fracaso.',
    'Un poco cada día rinde más que mucho de golpe. Tu constancia es tu mejor herramienta.',
    'Lo que hoy te parece difícil, dentro de unas semanas lo explicarás con tus palabras.',
    'Celebra cada bloque terminado: es una meta real que alcanzaste tú.',
    'Explicar un tema en voz alta es una de las formas más rápidas de aprenderlo.',
    'Si un tema se resiste, vuelve al recuadro «Explicado fácil» y empieza otra vez desde ahí.',
    'Tu ritmo es el correcto. Lo importante es seguir.',
    'Ya llegaste lejos. Este bloque es un paso más hacia tu objetivo.',
]


def split_obj(src, name):
    i = src.find(f'const {name}=')
    if i < 0:
        return None
    body = src[i + len(name) + 7:]
    try:
        return json.JSONDecoder().raw_decode(body)[0]
    except Exception:
        fixed = re.sub(r'(?<!\\)\\(?![\\"/bfnrtu])', r'\\\\', body)
        return json.JSONDecoder().raw_decode(fixed)[0]


def book_map():
    s = (WEB / 'index.html').read_text(encoding='utf-8')
    d = {}
    for a in re.finditer(r'<article class="course" data-k="([a-z]+)"(.*?)</article>', s, re.S):
        m = re.search(r'assets/books/(Libro_[^"]+\.pdf)', a.group(2))
        area = re.search(r'<p class="ar">([^<]+)', a.group(2))
        if m:
            d[a.group(1)] = (m.group(1), area.group(1).strip() if area else '')
    return d


def svg_img(svg, cls):
    if not svg:
        return ''
    if 'xmlns=' not in svg[:200]:
        svg = svg.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
    b = base64.b64encode(svg.encode('utf-8')).decode()
    return f'<img class="{cls}" src="data:image/svg+xml;base64,{b}" alt="">'


def para(text):
    text = (text or '').strip()
    if not text:
        return ''
    parts = [p.strip() for p in re.split(r'\n\s*\n', text) if p.strip()]
    return ''.join(f'<p>{E(p).replace(chr(10), "<br>")}</p>' for p in parts)


def clean_cap(cap):
    # El desarrollo viene como HTML propio del campus; se conserva y se limpian clases de resaltado de bloque.
    cap = re.sub(r'<script.*?</script>', '', cap or '', flags=re.S | re.I)
    return cap


def card_art(key):
    f = WEB / 'assets' / 'images' / 'course-cards' / f'{key}.svg'
    return f.read_text(encoding='utf-8') if f.exists() else None


def topic_code(prefix, bn, ti):
    return f'{prefix}{bn}.{ti}'


def build_html(key, book_file, area):
    src = (WEB / f'{key}.html').read_text(encoding='utf-8')
    P = split_obj(src, 'PAGE')
    FIG = split_obj(src, 'FIG') or {}
    blocks = P['blocks']
    ntop = sum(len(b['topics']) for b in blocks)
    nej = sum(len(t.get('ej') or []) for b in blocks for t in b['topics'])
    nq = sum(1 for b in blocks for t in b['topics'] if t.get('q'))
    nfig = sum(1 for b in blocks for t in b['topics'] if t.get('g') and FIG.get(t['g']))
    hero = P.get('hero') or '#0b1433'
    title = P['title']
    sub = P.get('sub', '')
    labels = P.get('labels') or {}
    lab_f = labels.get('f', 'Fórmulas y claves')
    weeks_total = 0

    h = []
    # ---------- Portada ----------
    h.append(f'''
<section class="cover">
  <div class="cv-top">{DD_MARK}<span>Campus de Estudio<small>{E(area) if area else 'Material de estudio'}</small></span></div>
  <div class="cv-art">{svg_img(card_art(key) or P.get('deco'), 'deco')}</div>
  <p class="cv-kicker">Libro de estudio · Edición 2</p>
  <h1 class="cv-title">{E(title)}</h1>
  <p class="cv-sub">{E(sub)}</p>
  <div class="cv-stats">
    <div><b>{len(blocks)}</b><span>bloques</span></div>
    <div><b>{ntop}</b><span>temas</span></div>
    <div><b>{nej}</b><span>ejercicios con respuesta</span></div>
    <div><b>{nq}</b><span>preguntas de práctica</span></div>
  </div>
  <p class="cv-foot">Explicado desde cero · Guía de estudio incluida · {E(SITE.replace('https://',''))}{E(key)}.html</p>
</section>''')

    # ---------- Bienvenida ----------
    h.append(f'''
<section class="page intro" id="bienvenida"><div class="runhead">{E(title)}</div>
  <h2 class="ch">Bienvenida</h2>
  <p class="lead">Este libro te acompaña en <strong>{E(title)}</strong> paso a paso. Está pensado para que aprendas desde cero, a tu ritmo, y para que veas tu avance en cada página.</p>
  <div class="hl-box pos"><b>Puedes lograrlo.</b> El libro divide el curso en {len(blocks)} bloques y {ntop} temas cortos. Cada tema se estudia en una sesión, y cada bloque termina con sus soluciones para que compruebes lo que ya sabes.</div>
  <h3>Qué vas a aprender</h3>
  <ol class="goals">{''.join(f'<li><b>{E(b["title"])}.</b> {E(b.get("desc",""))}</li>' for b in blocks)}</ol>
  <h3>Cómo está hecho cada tema</h3>
  <table class="legend">
    <tr><td><span class="pill easy">Explicado fácil</span></td><td>La idea con ejemplos de la vida diaria. Empieza siempre por aquí.</td></tr>
    <tr><td><span class="pill key">{E(lab_f)}</span></td><td>Lo que conviene copiar en tu cuaderno y repasar antes de un examen.</td></tr>
    <tr><td><span class="pill dev">Desarrollo</span></td><td>La explicación completa, con el lenguaje que usarás en clase y en el trabajo.</td></tr>
    <tr><td><span class="pill exm">Ejemplo</span></td><td>Un caso resuelto paso a paso{', con código y su resultado real' if any(t.get('exh') for b in blocks for t in b['topics']) else ''}.</td></tr>
    <tr><td><span class="pill prac">Practica</span></td><td>Ejercicios y una pregunta tipo examen. Las respuestas están al final de cada bloque.</td></tr>
  </table>
</section>''')

    # ---------- Guía de estudio ----------
    rows = []
    wk = 0
    for b in blocks:
        n = len(b['topics'])
        w = max(1, math.ceil(n / 4))
        rows.append((b, n, wk + 1, wk + w))
        wk += w
    weeks_total = wk
    h.append(f'''
<section class="page guide" id="guia">
  <h2 class="ch">Guía de estudio</h2>
  <p class="lead">Un plan realista: <strong>4 temas por semana</strong>, unos 40 minutos por tema. Con ese ritmo terminas el libro en <strong>{weeks_total} semanas</strong>. Si tienes más tiempo, avanza más rápido; si una semana se complica, retoma donde quedaste.</p>
  <table class="plan"><thead><tr><th>Bloque</th><th>Temas</th><th>Semanas</th><th>Hecho</th></tr></thead><tbody>
  {''.join(f'<tr><td><b>{E(b.get("label") or "")}</b> {E(b["title"])}</td><td>{n}</td><td>{a if a==z else f"{a} a {z}"}</td><td><span class="box"></span></td></tr>' for b,n,a,z in rows)}
  </tbody></table>
  <h3>Una sesión de estudio de 40 minutos</h3>
  <ol class="steps">
    <li><b>5 min:</b> lee «Explicado fácil» y cuenta la idea con tus palabras.</li>
    <li><b>15 min:</b> lee el desarrollo y copia en tu cuaderno los puntos clave.</li>
    <li><b>10 min:</b> rehaz el ejemplo sin mirar la solución.</li>
    <li><b>10 min:</b> resuelve los ejercicios y la pregunta de práctica, y corrígelos con las soluciones del bloque.</li>
  </ol>
  <h3>Tres hábitos que hacen la diferencia</h3>
  <div class="habits">
    <div><b>Repaso espaciado</b><span>Vuelve a cada tema al día siguiente, a los 3 días y a la semana. Cinco minutos bastan.</span></div>
    <div><b>Aprende del error</b><span>Anota cada ejercicio que fallaste y por qué. Esa lista es tu mejor guía de repaso.</span></div>
    <div><b>Practica en la app</b><span>El curso en línea guarda tu progreso y tiene más preguntas para practicar.</span></div>
  </div>
  <div class="hl-box pos"><b>Recuerda:</b> no compites con nadie. Cada semana que cumples el plan es un logro que vale la pena reconocer.</div>
</section>''')

    # ---------- Índice ----------
    toc = ['<section class="page toc" id="indice"><h2 class="ch">Contenido</h2><ul class="toc-l">',
           '<li class="t0"><a href="#bienvenida">Bienvenida</a></li><li class="t0"><a href="#guia">Guía de estudio</a></li>']
    for bi, b in enumerate(blocks):
        toc.append(f'<li class="t1"><a href="#b{bi}">{E(b.get("label") or "")} · {E(b["title"])}</a></li>')
        for ti, t in enumerate(b['topics']):
            toc.append(f'<li class="t2"><a href="#t{bi}_{ti}">{E(t["t"])}</a></li>')
        toc.append(f'<li class="t2 sol"><a href="#r{bi}">Hoja de repaso</a></li>')
        toc.append(f'<li class="t2 sol"><a href="#s{bi}">Soluciones del bloque</a></li>')
    toc.append('<li class="t0"><a href="#final">Tu logro y siguientes pasos</a></li></ul></section>')
    h.append(''.join(toc))

    # ---------- Bloques ----------
    for bi, b in enumerate(blocks):
        bc = b.get('color') or hero
        lab = b.get('label') or f'B{bi+1}'
        h.append(f'''
<section class="bopen" id="b{bi}" style="--bc:{E(bc)}">
  <p class="bo-k">Bloque {bi+1} de {len(blocks)}{(' · ' + E(b.get('fase'))) if b.get('fase') else ''}</p>
  <p class="bo-lab">{E(lab)}</p>
  <h2 class="bo-t">{E(b['title'])}</h2>
  <p class="bo-d">{E(b.get('desc',''))}</p>
  <h3>Al terminar este bloque sabrás</h3>
  <ol class="bo-list">{''.join(f'<li>{E(t["t"])}</li>' for t in b['topics'])}</ol>
  <div class="bo-cheer">{E(ANIMO[bi % len(ANIMO)])}</div>
</section>''')
        for ti, t in enumerate(b['topics']):
            code = f'{lab}.{ti+1}'
            parts = [f'<article class="topic" id="t{bi}_{ti}" style="--bc:{E(bc)}">',
                     f'<header class="th"><span class="tcode">{E(code)}</span><h3 class="tt">{E(t["t"])}</h3></header>']
            if t.get('s'):
                parts.append(f'<div class="easy"><p class="lbl">Explicado fácil</p>{para(t["s"])}</div>')
            if t.get('cap') and t.get('exp'):
                capt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t['cap'])).strip()
                ex1 = re.sub(r'\s+', ' ', str(t['exp'])).strip()
                if ex1[:60] not in capt:
                    parts.append(f'<div class="idea"><p class="lbl">Idea clave</p>{para(ex1)}</div>')
            if t.get('f'):
                items = [x.strip() for x in t['f'].split(' · ') if x.strip()]
                if len(items) > 1:
                    parts.append(f'<div class="key"><p class="lbl">{E(lab_f)}</p><ul>{"".join(f"<li>{E(x)}</li>" for x in items)}</ul></div>')
                else:
                    parts.append(f'<div class="key"><p class="lbl">{E(lab_f)}</p><p>{E(t["f"])}</p></div>')
            parts.append('<div class="dev"><p class="lbl">Desarrollo</p>')
            parts.append(clean_cap(t['cap']) if t.get('cap') else para(t.get('exp')))
            parts.append('</div>')
            if t.get('g') and FIG.get(t['g']):
                parts.append(f'<figure>{svg_img(FIG[t["g"]], "fig")}</figure>')
            if t.get('exh') and isinstance(t['exh'], dict) and t['exh'].get('c'):
                parts.append(f'<div class="exm"><p class="lbl">Ejemplo con resultado</p><pre class="code">{t["exh"]["c"]}</pre>')
                if t['exh'].get('o'):
                    parts.append(f'<p class="lbl out">Resultado</p><pre class="outp">{E(t["exh"]["o"])}</pre>')
                parts.append('</div>')
            elif t.get('ex'):
                ex = t['ex']
                looks_code = bool(re.search(r'(^|\n)\s*(import |def |print\(|SELECT |#include|public |console\.|let |const |\$ |func |library\()', ex))
                body = f'<pre class="code">{E(ex)}</pre>' if looks_code else f'<div class="exm-t">{para(ex)}</div>'
                parts.append(f'<div class="exm"><p class="lbl">{E(labels.get("e", "Ejemplo resuelto"))}</p>{body}</div>')
            prac = []
            if t.get('ej'):
                prac.append('<p class="lbl">Ejercicios</p><ol class="ej">' + ''.join(f'<li>{E(q)}</li>' for q, _ in t['ej']) + '</ol>')
            if t.get('q') and isinstance(t.get('o'), list):
                prac.append(f'<p class="lbl">{E(labels.get("q", "Pregunta de práctica"))}</p><p class="q">{E(t["q"])}</p>'
                            '<ol class="opts">' + ''.join(f'<li>{E(str(o))}</li>' for o in t['o']) + '</ol>')
            if prac:
                parts.append('<div class="prac">' + ''.join(prac) + '</div>')
            parts.append('</article>')
            h.append(''.join(parts))
        # Hoja de repaso
        rep = [f'<section class="rep" id="r{bi}" style="--bc:{E(bc)}"><h2 class="sh">Hoja de repaso · {E(lab)} {E(b["title"])}</h2>',
               '<p class="sm">Una idea por tema. Cubre el texto y trata de explicarlo con tus palabras: si puedes, ya lo dominas.</p><dl class="repl">']
        for ti, t in enumerate(b['topics']):
            src = re.sub(r'\s+', ' ', str(t.get('exp') or re.sub(r'<[^>]+>', ' ', t.get('cap') or ''))).strip()
            sents = re.split(r'(?<=[.!?])\s+', src)
            short = ' '.join(sents[:2])
            if len(short) > 420:
                short = short[:400].rsplit(' ', 1)[0] + '…'
            rep.append(f'<dt>{E(lab)}.{ti+1} {E(t["t"])}</dt><dd>{E(short)}</dd>')
        rep.append('</dl></section>')
        h.append(''.join(rep))
        # Soluciones
        sol = [f'<section class="sols" id="s{bi}" style="--bc:{E(bc)}"><h2 class="sh">Soluciones · {E(lab)} {E(b["title"])}</h2>',
               '<p class="sm">Corrige con calma. Si fallaste algo, vuelve al tema y repasa el desarrollo: así se fija el aprendizaje.</p>']
        for ti, t in enumerate(b['topics']):
            code = f'{lab}.{ti+1}'
            items = []
            for k, (q, a) in enumerate(t.get('ej') or [], 1):
                items.append(f'<li><span class="n">{k}.</span> {E(str(a))}</li>')
            if t.get('q') and isinstance(t.get('a'), int) and isinstance(t.get('o'), list) and 0 <= t['a'] < len(t['o']):
                items.append(f'<li class="qa"><span class="n">Práctica:</span> <b>{chr(65 + t["a"])})</b> {E(str(t["o"][t["a"]]))}. {E(t.get("why") or "")}</li>')
            if items:
                sol.append(f'<div class="sol"><p class="sc">{E(code)} · {E(t["t"])}</p><ul>{"".join(items)}</ul></div>')
        sol.append('<div class="check"><b>Lista de avance del bloque</b><ul>' +
                   ''.join(f'<li><span class="box"></span>{E(t["t"])}</li>' for t in b['topics']) + '</ul></div></section>')
        h.append(''.join(sol))

    # ---------- Final ----------
    h.append(f'''
<section class="final" id="final">
  <div class="fin-card">
    {DD_MARK}
    <p class="fin-k">Campus de Estudio</p>
    <h2>¡Lo lograste!</h2>
    <p class="fin-t">Completaste el libro de <strong>{E(title)}</strong>: {len(blocks)} bloques, {ntop} temas y {nej} ejercicios.</p>
    <div class="fin-sign"><div><span></span>Tu nombre</div><div><span></span>Fecha</div></div>
  </div>
  <h3>Siguientes pasos</h3>
  <ul class="next">
    <li><b>Haz un repaso final</b> con las listas de avance: marca lo que dominas y vuelve a lo que aún dudas.</li>
    <li><b>Practica en línea</b> en {E(SITE.replace('https://',''))}{E(key)}.html, donde se guarda tu progreso.</li>
    <li><b>Enséñale un tema a alguien.</b> Si puedes explicarlo, lo dominas.</li>
  </ul>
  <p class="fin-cr">Campus de Estudio · Creado por Dody Dueñas Remache · Edición 2, diciembre de 2026</p>
</section>''')

    css = katex_css() + '\n' + (HERE / 'book.css').read_text(encoding='utf-8')
    doc = f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>{E(title)} · Campus de Estudio</title>
<meta name="author" content="Campus de Estudio"><meta name="description" content="{E(sub)}">
<style>{css}</style><style>:root{{--hero:{E(hero)}}}</style></head><body data-title="{E(title)}">
{''.join(h)}
</body></html>'''
    return doc, dict(blocks=len(blocks), topics=ntop, ej=nej, q=nq, figs=nfig, weeks=weeks_total)


def main(argv):
    import weasyprint
    m = book_map()
    keys = list(m) if '--all' in argv else [a for a in argv if not a.startswith('-')]
    OUT.mkdir(exist_ok=True)
    for k in keys:
        if not (WEB / f'{k}.html').exists():
            print('sin página', k); continue
        src = (WEB / f'{k}.html').read_text(encoding='utf-8')
        if 'const PAGE=' not in src:
            print('sin PAGE (se conserva el libro actual)', k); continue
        book, area = m[k]
        t0 = time.time()
        doc, st = build_html(k, book, area)
        (OUT / f'{k}.html').write_text(doc, encoding='utf-8')
        weasyprint.HTML(string=doc, base_url=str(HERE)).write_pdf(OUT / book)
        print(k, book, st, f'{time.time()-t0:.1f}s', flush=True)


if __name__ == '__main__':
    main(sys.argv[1:])
