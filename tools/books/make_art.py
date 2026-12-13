#!/usr/bin/env python3
"""Ilustraciones de curso con la identidad DD (edición 2).

Escribe web/assets/images/course-cards/<clave>.svg (tarjeta azul noche) y devuelve,
para los cursos con PAGE, la versión para la cabecera (PAGE.deco: círculo de acento
en la esquina con el pictograma en azul noche). Sin url(), href ni scripts.
"""
import html, json, re, sys
from pathlib import Path

WEB = Path(__file__).resolve().parents[2] / 'web'
CARDS = WEB / 'assets' / 'images' / 'course-cards'
NAVY, PANEL, LINE, YEL, TEAL, BLUE, INK = '#0b1433', '#121f4d', '#26347a', '#f7e463', '#4fc1c6', '#3b4fd8', '#eef1ff'
FONT = "'Red Hat Display','Segoe UI',system-ui,sans-serif"

# clave: (título, acento, pictograma, monograma)
COURSES = {
 'ingles': ('Inglés', '#5b8cff', 'bubbles', 'A0→C2'),
 'traductor': ('Traductor de voz', '#5b8cff', 'mic', 'ES⇄EN'),
 'gram': ('Gramática inglesa', '#7aa2ff', 'book', 'ABC'),
 'matematicas': ('Matemáticas', '#f7c948', 'curve', 'π x²'),
 'fisica': ('Física', '#ff8a5b', 'atom', 'F=ma'),
 'lenguaje': ('Lenguaje', '#ff7aa8', 'book', 'Ñ Aa'),
 'simulacro': ('Simulacro UG', '#f7e463', 'stopwatch', 'UG'),
 'python': ('Python', '#5fa8e8', 'code', 'Py'),
 'r': ('R y RStudio', '#6f9cf2', 'code', 'R'),
 'sql': ('SQL', '#3cc6d8', 'database', 'SQL'),
 'java': ('Java', '#ff8f5a', 'code', 'Java'),
 'javascript': ('JavaScript', '#f7d83b', 'code', 'JS'),
 'cpp': ('C++', '#5b9bff', 'code', 'C++'),
 'go': ('Go', '#4fd1d9', 'code', 'Go'),
 'bash': ('Bash, Linux y Git', '#7bd88f', 'terminal', 'Git'),
 'notacion': ('Notación matemática', '#4fc1c6', 'sigma', '∑ √'),
 'conj': ('Teoría de conjuntos', '#9d8cff', 'venn', 'A∪B'),
 'logica': ('Lógica matemática', '#ff8fb3', 'table', 'p→q'),
 'logprog': ('Lógica de programación', '#6f8cff', 'flow', 'IF'),
 'excel': ('Excel', '#3ccf7f', 'grid', 'XLSX'),
 'sheets': ('Google Sheets', '#39d0a0', 'grid', 'Sheets'),
 'tableau': ('Tableau', '#8f8cff', 'scatter', 'Viz'),
 'powerbi': ('Power BI', '#f7c948', 'bars', 'BI'),
 'datos': ('Ciencia de Datos', '#3fd6b5', 'nodes', 'DS'),
 'cdatos': ('Fundamentos de Ciencia de Datos', '#4fc1c6', 'magnifier', 'Datos'),
 'adatos': ('Análisis de Datos', '#5cb8ff', 'bars', 'EDA'),
 'ml': ('Machine Learning', '#a78bff', 'nodes', 'ML'),
 'mle': ('ML Engineering', '#ff9f5a', 'pipeline', 'MLOps'),
 'genai': ('IA Generativa', '#e48bff', 'spark', 'IA'),
 'auto': ('Automatización e IA', '#9be36b', 'gear', 'Auto'),
 'back': ('Backend', '#a78bff', 'server', 'API'),
 'front': ('Frontend', '#ff9a6b', 'browser', 'HTML'),
 'fluidos': ('Mecánica de fluidos', '#4fb3ff', 'waves', 'ρ v'),
 'termo': ('Termodinámica', '#ff7a5b', 'thermo', 'ΔU'),
 'termoflu': ('Termofluidos', '#ff8fa3', 'thermowave', 'Q·T'),
 'edo': ('Ecuaciones diferenciales', '#5cb8ff', 'slope', 'dy/dx'),
 'cmv': ('Cálculo multivariable', '#4fd1c5', 'surface', '∂f'),
 'alg': ('Álgebra lineal', '#f7b955', 'matrix', 'Ax=b'),
 'est': ('Estadística', '#ff9f5a', 'bell', 'μ σ'),
 'cont': ('Contabilidad', '#9d8cff', 'ledger', 'Debe'),
 'fin': ('Finanzas', '#3fd6a0', 'coins', '$ %'),
 'eco': ('Economía', '#f7b955', 'supply', 'PIB'),
 'prod': ('Producción', '#4fd1b0', 'gear', 'KPI'),
 'io': ('Investigación de operaciones', '#ff7aa8', 'graph', 'OPT'),
 'comunic': ('Comunicación profesional', '#4fc1c6', 'bubbles', 'Hola'),
 'literatura': ('Literatura', '#ff8fc0', 'book', 'Aa'),
 'elec': ('Electricidad', '#f7d83b', 'bolt', 'V=IR'),
 'refri': ('Refrigeración', '#5cd0ff', 'snow', '°C'),
 'sold': ('Soldadura', '#ff8a4b', 'flame', 'MIG'),
 'pc': ('Reparación de PC', '#ff7a9a', 'chip', 'PC'),
}

R = 'stroke-linecap="round" stroke-linejoin="round" fill="none"'
RL = 'stroke-linecap="round" stroke-linejoin="round"'


def ic(kind, s, a, b):
    """Pictograma dentro de la caja 55..145 × 45..135. s: trazo principal, a: acento, b: fondo del icono."""
    w = 'stroke-width="7"'
    t = 'stroke-width="5"'
    if kind == 'code':
        return (f'<rect x="52" y="48" width="96" height="76" rx="12" fill="{b}" stroke="{s}" {t}/>'
                f'<path d="M52 66h96" stroke="{s}" {t}/><circle cx="63" cy="57" r="3" fill="{a}"/><circle cx="73" cy="57" r="3" fill="{s}"/>'
                f'<path d="M82 82l-12 12 12 12M118 82l12 12-12 12" stroke="{a}" {w} {R}/><path d="M106 78l-12 32" stroke="{s}" {t} {R}/>')
    if kind == 'terminal':
        return (f'<rect x="52" y="48" width="96" height="76" rx="12" fill="{b}" stroke="{s}" {t}/>'
                f'<path d="M66 76l14 12-14 12" stroke="{a}" {w} {R}/><path d="M88 104h26" stroke="{s}" {w} {R}/>'
                f'<circle cx="132" cy="62" r="4" fill="{a}"/>')
    if kind == 'database':
        return (f'<ellipse cx="100" cy="58" rx="36" ry="12" fill="{b}" stroke="{s}" {t}/>'
                f'<path d="M64 58v62c0 7 16 12 36 12s36-5 36-12V58" stroke="{s}" {t} {R}/>'
                f'<path d="M64 80c0 7 16 12 36 12s36-5 36-12M64 100c0 7 16 12 36 12s36-5 36-12" stroke="{a}" {t} {R}/>')
    if kind == 'bars':
        return (f'<path d="M56 128h90M56 50v78" stroke="{s}" {t} {R}/>'
                f'<rect x="68" y="96" width="14" height="28" rx="3" fill="{s}"/><rect x="90" y="80" width="14" height="44" rx="3" fill="{a}"/>'
                f'<rect x="112" y="64" width="14" height="60" rx="3" fill="{s}"/><path d="M70 82l22-18 22 6 22-20" stroke="{a}" {t} {R}/>')
    if kind == 'grid':
        cells = ''.join(f'<path d="M56 {y}h88" stroke="{s}" stroke-width="3"/>' for y in (70, 90, 110))
        cells += ''.join(f'<path d="M{x} 50v80" stroke="{s}" stroke-width="3"/>' for x in (82, 112))
        return (f'<rect x="56" y="50" width="88" height="80" rx="8" fill="{b}" stroke="{s}" {t}/>{cells}'
                f'<rect x="84" y="92" width="26" height="16" fill="{a}"/><path d="M58 60h22" stroke="{a}" {t} {R}/>')
    if kind == 'scatter':
        pts = [(70, 112), (80, 100), (92, 104), (100, 86), (112, 80), (122, 70), (132, 62), (86, 118), (118, 92)]
        return (f'<path d="M56 128h90M56 50v78" stroke="{s}" {t} {R}/>' + ''.join(
            f'<circle cx="{x}" cy="{y}" r="5" fill="{a if i % 3 == 0 else s}"/>' for i, (x, y) in enumerate(pts))
            + f'<path d="M64 118l76-62" stroke="{a}" stroke-width="3" stroke-dasharray="6 6"/>')
    if kind == 'nodes':
        L = [(62, [70, 110]), (100, [56, 90, 124]), (138, [74, 106])]
        e = ''
        for (x1, ys1), (x2, ys2) in zip(L, L[1:]):
            for y1 in ys1:
                for y2 in ys2:
                    e += f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{s}" stroke-width="2.5" opacity=".7"/>'
        n = ''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="{a if x == 100 else b}" stroke="{s}" stroke-width="4"/>' for x, ys in L for y in ys)
        return e + n
    if kind == 'magnifier':
        return (f'<rect x="58" y="92" width="12" height="30" rx="3" fill="{s}"/><rect x="76" y="76" width="12" height="46" rx="3" fill="{s}"/>'
                f'<circle cx="114" cy="76" r="24" fill="{b}" stroke="{a}" {w}/><path d="M131 93l16 16" stroke="{a}" stroke-width="10" {R}/>'
                f'<path d="M104 84l8-10 8 6" stroke="{s}" {t} {R}/>')
    if kind == 'pipeline':
        return (f'<rect x="50" y="78" width="26" height="26" rx="6" fill="{b}" stroke="{s}" {t}/><rect x="87" y="78" width="26" height="26" rx="6" fill="{a}"/>'
                f'<rect x="124" y="78" width="26" height="26" rx="6" fill="{b}" stroke="{s}" {t}/>'
                f'<path d="M76 91h11M113 91h11" stroke="{s}" {t}/><path d="M63 70c10-24 64-24 74 0" stroke="{a}" {t} {R}/><path d="M130 62l7 8-10 3" stroke="{a}" {t} {R}/>'
                f'<path d="M63 112c10 24 64 24 74 0" stroke="{s}" {t} {R} stroke-dasharray="2 9"/>')
    if kind == 'spark':
        star = 'M100 46c4 26 12 34 38 38-26 4-34 12-38 38-4-26-12-34-38-38 26-4 34-12 38-38z'
        return (f'<path d="{star}" fill="{a}"/><path d="M136 108c2 10 5 13 14 15-9 2-12 5-14 15-2-10-5-13-14-15 9-2 12-5 14-15z" fill="{s}"/>'
                f'<circle cx="62" cy="58" r="5" fill="{s}"/>')
    if kind == 'gear':
        teeth = ''.join(f'<rect x="94" y="46" width="12" height="18" rx="3" fill="{s}" transform="rotate({k*45} 100 90)"/>' for k in range(8))
        return teeth + f'<circle cx="100" cy="90" r="30" fill="{b}" stroke="{s}" stroke-width="8"/><circle cx="100" cy="90" r="11" fill="{a}"/>'
    if kind == 'server':
        rows = ''.join(f'<rect x="58" y="{y}" width="84" height="24" rx="6" fill="{b}" stroke="{s}" {t}/><circle cx="72" cy="{y+12}" r="4" fill="{a}"/><path d="M90 {y+12}h38" stroke="{s}" stroke-width="4" {R}/>' for y in (50, 80, 110))
        return rows
    if kind == 'browser':
        return (f'<rect x="50" y="50" width="100" height="78" rx="10" fill="{b}" stroke="{s}" {t}/><path d="M50 68h100" stroke="{s}" {t}/>'
                f'<circle cx="61" cy="59" r="3" fill="{a}"/><rect x="62" y="80" width="34" height="36" rx="5" fill="{a}"/>'
                f'<path d="M106 84h32M106 98h32M106 112h20" stroke="{s}" stroke-width="5" {R}/>')
    if kind == 'curve':
        return (f'<path d="M54 120h94M66 132V48" stroke="{s}" {t} {R}/><path d="M60 118C80 118 84 58 102 58s22 46 44 46" stroke="{a}" {w} {R}/>'
                f'<circle cx="102" cy="58" r="6" fill="{s}"/>')
    if kind == 'sigma':
        return (f'<path d="M126 52H70l28 38-28 38h56" stroke="{a}" stroke-width="9" {R}/><path d="M128 52v8M128 120v8" stroke="{s}" {t} {R}/>')
    if kind == 'venn':
        return (f'<circle cx="84" cy="90" r="30" fill="{a}" opacity=".55"/><circle cx="116" cy="90" r="30" fill="{s}" opacity=".35"/>'
                f'<circle cx="84" cy="90" r="30" stroke="{a}" {t} fill="none"/><circle cx="116" cy="90" r="30" stroke="{s}" {t} fill="none"/>')
    if kind == 'table':
        rows = ''
        vals = [('V', 'V'), ('V', 'F'), ('F', 'V'), ('F', 'F')]
        for i, (p, q) in enumerate(vals):
            y = 64 + i * 18
            rows += f'<circle cx="80" cy="{y}" r="5" fill="{s if p == "V" else "none"}" stroke="{s}" stroke-width="3"/><circle cx="104" cy="{y}" r="5" fill="{s if q == "V" else "none"}" stroke="{s}" stroke-width="3"/>'
            rows += f'<circle cx="128" cy="{y}" r="5" fill="{a if not (p == "V" and q == "F") else "none"}" stroke="{a}" stroke-width="3"/>'
        return f'<rect x="64" y="48" width="80" height="84" rx="8" fill="{b}" stroke="{s}" {t}/><path d="M116 52v76" stroke="{s}" stroke-width="3"/>' + rows
    if kind == 'flow':
        return (f'<rect x="78" y="46" width="44" height="20" rx="10" fill="{b}" stroke="{s}" {t}/><path d="M100 66v10" stroke="{s}" {t}/>'
                f'<path d="M100 76l22 16-22 16-22-16z" fill="{a}"/><path d="M78 92H60v26M122 92h18v26" stroke="{s}" {t} {R}/>'
                f'<rect x="48" y="118" width="26" height="16" rx="4" fill="{s}"/><rect x="126" y="118" width="26" height="16" rx="4" fill="{s}"/>')
    if kind == 'slope':
        segs = ''.join(f'<path d="M{x-6} {y+3}l12 -6" stroke="{s}" stroke-width="3" {R}/>' for x in (66, 86, 106, 126) for y in (60, 84, 108))
        return segs + f'<path d="M58 120C82 112 96 88 142 56" stroke="{a}" {w} {R}/>'
    if kind == 'surface':
        return (f'<path d="M100 96V46M100 96l-44 24M100 96l44 24" stroke="{s}" {t} {R}/>'
                f'<path d="M62 92c12-22 30-28 38-14s26 8 38-10" stroke="{a}" {w} {R}/><path d="M70 108c10-12 24-14 30-4s22 6 32-6" stroke="{a}" stroke-width="4" {R} opacity=".7"/>')
    if kind == 'matrix':
        dots = ''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="{a if x - y == 10 else s}"/>' for x in (76, 100, 124) for y in (66, 90, 114))
        return (f'<path d="M64 52h-8v76h8M136 52h8v76h-8" stroke="{s}" {t} {R}/>' + dots)
    if kind == 'bell':
        return (f'<path d="M52 124h96" stroke="{s}" {t} {R}/><path d="M56 122C80 122 84 54 100 54s20 68 44 68" stroke="{a}" {w} {R}/>'
                f'<path d="M100 56v66" stroke="{s}" stroke-width="3" stroke-dasharray="5 5"/><path d="M80 98v24M120 98v24" stroke="{s}" stroke-width="3" opacity=".6"/>')
    if kind == 'ledger':
        return (f'<rect x="58" y="46" width="84" height="88" rx="8" fill="{b}" stroke="{s}" {t}/><path d="M100 50v80M62 66h76" stroke="{s}" stroke-width="3"/>'
                f'<path d="M68 80h22M68 94h18M68 108h22M110 80h22M110 94h14" stroke="{s}" stroke-width="4" {R}/><path d="M110 112h22" stroke="{a}" stroke-width="6" {R}/>')
    if kind == 'coins':
        stack = ''.join(f'<ellipse cx="80" cy="{y}" rx="22" ry="8" fill="{b}" stroke="{s}" stroke-width="4"/>' for y in (122, 110, 98, 86))
        return stack + (f'<path d="M110 118l12-18 10 8 16-30" stroke="{a}" {w} {R}/><path d="M138 76h11v11" stroke="{a}" {w} {R}/>')
    if kind == 'supply':
        return (f'<path d="M56 128h90M56 50v78" stroke="{s}" {t} {R}/><path d="M64 60c20 40 44 56 76 60" stroke="{a}" {w} {R}/>'
                f'<path d="M64 120c26-4 52-28 76-62" stroke="{s}" {w} {R}/><circle cx="101" cy="98" r="7" fill="{YEL}"/>')
    if kind == 'graph':
        N = {'a': (60, 92), 'b': (92, 58), 'c': (96, 120), 'd': (140, 84)}
        E = [('a', 'b'), ('a', 'c'), ('b', 'd'), ('c', 'd'), ('b', 'c')]
        best = {('a', 'b'), ('b', 'd')}
        e = ''.join(f'<path d="M{N[u][0]} {N[u][1]}L{N[v][0]} {N[v][1]}" stroke="{a if (u, v) in best else s}" stroke-width="{6 if (u, v) in best else 3}" {R}/>' for u, v in E)
        return e + ''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="{b}" stroke="{s}" stroke-width="4"/>' for x, y in N.values())
    if kind == 'bubbles':
        return (f'<path d="M54 56h58a10 10 0 0 1 10 10v26a10 10 0 0 1-10 10H76l-14 12v-12h-8a10 10 0 0 1-10-10V66a10 10 0 0 1 10-10z" fill="{b}" stroke="{s}" {t} {RL}/>'
                f'<path d="M98 84h38a10 10 0 0 1 10 10v20a10 10 0 0 1-10 10h-4v10l-12-10H98a10 10 0 0 1-10-10V94a10 10 0 0 1 10-10z" fill="{a}"/>'
                f'<path d="M62 74h40M62 86h26" stroke="{s}" stroke-width="4" {R}/>')
    if kind == 'mic':
        return (f'<rect x="86" y="46" width="28" height="50" rx="14" fill="{a}"/><path d="M72 84c0 18 12 28 28 28s28-10 28-28M100 112v18M86 132h28" stroke="{s}" {t} {R}/>')
    if kind == 'book':
        return (f'<path d="M100 60c-14-10-30-12-46-10v70c16-2 32 0 46 10 14-10 30-12 46-10V50c-16-2-32 0-46 10z" fill="{b}" stroke="{s}" {t} {RL}/>'
                f'<path d="M100 60v70" stroke="{s}" {t}/><path d="M64 70c10 0 18 2 26 6M64 86c10 0 18 2 26 6" stroke="{a}" stroke-width="4" {R}/>'
                f'<path d="M110 76c8-4 16-6 26-6M110 92c8-4 16-6 26-6M110 108c8-4 16-6 26-6" stroke="{s}" stroke-width="4" {R} opacity=".7"/>')
    if kind == 'stopwatch':
        return (f'<circle cx="100" cy="94" r="38" fill="{b}" stroke="{s}" stroke-width="7"/><path d="M92 46h16M100 46v10M128 62l8-8" stroke="{s}" {t} {R}/>'
                f'<path d="M100 94V70" stroke="{a}" {w} {R}/><path d="M100 94l16 10" stroke="{s}" {t} {R}/><circle cx="100" cy="94" r="5" fill="{a}"/>')
    if kind == 'atom':
        return (f'<ellipse cx="100" cy="90" rx="46" ry="17" stroke="{s}" {t} fill="none"/>'
                f'<ellipse cx="100" cy="90" rx="46" ry="17" stroke="{s}" {t} fill="none" transform="rotate(60 100 90)"/>'
                f'<ellipse cx="100" cy="90" rx="46" ry="17" stroke="{a}" {t} fill="none" transform="rotate(-60 100 90)"/><circle cx="100" cy="90" r="9" fill="{a}"/>')
    if kind == 'waves':
        return ''.join(f'<path d="M52 {y}c12-12 24-12 32 0s20 12 32 0 20-12 32 0" stroke="{a if i == 1 else s}" stroke-width="{7 if i == 1 else 5}" {R}/>' for i, y in enumerate((66, 90, 114)))
    if kind in ('thermo', 'thermowave'):
        th = (f'<path d="M92 112V58a10 10 0 0 1 20 0v54" stroke="{s}" {t} {RL} fill="{b}"/><circle cx="102" cy="118" r="16" fill="{a}"/>'
              f'<path d="M102 116V74" stroke="{a}" stroke-width="8" {R}/>')
        if kind == 'thermowave':
            th = th.replace('M92', 'M74').replace('M102', 'M84').replace('cx="102"', 'cx="84"')
            th += ''.join(f'<path d="M112 {y}c6-6 12-6 16 0s10 6 16 0" stroke="{s}" stroke-width="4" {R}/>' for y in (70, 90, 110))
        else:
            th += f'<path d="M124 64h14M124 80h10M124 96h14" stroke="{s}" stroke-width="4" {R}/>'
        return th
    if kind == 'bolt':
        return (f'<path d="M108 44L70 98h26l-6 40 40-56h-28z" fill="{a}" stroke="{a}" stroke-width="3" stroke-linejoin="round"/>'
                f'<path d="M52 128h20M128 128h20" stroke="{s}" {t} {R}/>')
    if kind == 'snow':
        arms = ''.join(f'<g transform="rotate({k*60} 100 90)"><path d="M100 90V46M100 58l-9-9M100 58l9-9" stroke="{s if k % 2 else a}" {t} {R}/></g>' for k in range(6))
        return arms + f'<circle cx="100" cy="90" r="7" fill="{a}"/>'
    if kind == 'flame':
        return (f'<path d="M100 44c18 20 28 34 28 52a28 28 0 0 1-56 0c0-12 6-20 12-26 2 10 6 14 10 16-2-18 2-30 6-42z" fill="{a}"/>'
                f'<path d="M100 82c8 8 12 14 12 22a12 12 0 0 1-24 0c0-6 4-12 12-22z" fill="{YEL}"/><path d="M60 132h80" stroke="{s}" stroke-width="7" {R}/>')
    if kind == 'chip':
        pins = ''.join(f'<path d="M{x} 50v-8M{x} 130v8" stroke="{s}" stroke-width="4" {R}/>' for x in (80, 100, 120))
        pins += ''.join(f'<path d="M60 {y}h-8M140 {y}h8" stroke="{s}" stroke-width="4" {R}/>' for y in (70, 90, 110))
        return pins + f'<rect x="60" y="50" width="80" height="80" rx="10" fill="{b}" stroke="{s}" {t}/><rect x="80" y="70" width="40" height="40" rx="6" fill="{a}"/>'
    raise KeyError(kind)


def esc(x):
    return html.escape(x, quote=True)


def card(key):
    title, acc, kind, mono = COURSES[key]
    lw = max(44, 16 + 11 * len(mono))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" role="img" aria-label="{esc(title)}">'
            f'<title>{esc(title)}</title>'
            f'<defs><clipPath id="t-{key}"><rect width="200" height="200" rx="40"/></clipPath></defs>'
            f'<g clip-path="url(#t-{key})"><rect width="200" height="200" fill="{NAVY}"/>'
            f'<circle cx="168" cy="26" r="92" fill="{acc}" opacity=".16"/><circle cx="20" cy="190" r="70" fill="{BLUE}" opacity=".28"/></g>'
            f'<rect x="1.5" y="1.5" width="197" height="197" rx="38.5" fill="none" stroke="{LINE}" stroke-width="3"/>'
            f'<g transform="translate(0 -6)">{ic(kind, INK, acc, PANEL)}</g>'
            f'<rect x="22" y="150" width="{lw}" height="30" rx="15" fill="{YEL}"/>'
            f'<text x="{22 + lw/2}" y="170.5" text-anchor="middle" font-family="{FONT}" font-weight="800" font-size="15" fill="{NAVY}">{esc(mono)}</text>'
            f'<rect x="{30 + lw}" y="163" width="{max(10, 150 - 30 - lw)}" height="4" rx="2" fill="{acc}" opacity=".55"/>'
            '</svg>')


def deco(key):
    title, acc, kind, mono = COURSES[key]
    return (f'<svg class="deco" viewBox="0 0 200 200" aria-hidden="true">'
            f'<circle cx="130" cy="70" r="80" fill="{acc}"/><circle cx="130" cy="70" r="80" fill="none" stroke="{YEL}" stroke-width="3" opacity=".8"/>'
            f'<g transform="translate(130 60) scale(.62) translate(-100 -90)">{ic(kind, NAVY, NAVY, acc)}</g>'
            f'<text x="130" y="128" text-anchor="middle" font-family="{FONT}" font-weight="800" font-size="17" fill="{NAVY}">{esc(mono)}</text></svg>')


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else CARDS
    out.mkdir(parents=True, exist_ok=True)
    for k in COURSES:
        (out / f'{k}.svg').write_text(card(k), encoding='utf-8')
    (Path(__file__).resolve().parent / 'out').mkdir(exist_ok=True)
    (Path(__file__).resolve().parent / 'out' / '_deco.json').write_text(json.dumps({k: deco(k) for k in COURSES}, ensure_ascii=False), encoding='utf-8')
    print(len(COURSES), 'ilustraciones en', out)
