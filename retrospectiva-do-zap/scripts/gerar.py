#!/usr/bin/env python3
"""python gerar.py dados.json PASTA  -> PNGs 1080x1920 numerados (SVG se não houver como converter)."""
import json, os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desenho import Curvas
from telas import monta

def _chrome(svg, png, w, h):
    c = next((x for x in map(shutil.which, ('google-chrome', 'chromium', 'chromium-browser', 'chrome')) if x), None)
    if not c: raise RuntimeError('sem chrome')
    ht = svg[:-4] + '.html'; open(ht, 'w', encoding='utf-8').write('<meta charset=utf-8><style>body{margin:0}svg{display:block}</style>' + open(svg, encoding='utf-8').read())
    subprocess.run([c, '--headless', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', f'--window-size={w},{h}', f'--screenshot={png}', 'file://' + os.path.abspath(ht)], capture_output=True, timeout=60); os.remove(ht)
def _cairo(svg, png, w, h):
    import cairosvg; cairosvg.svg2png(url=svg, write_to=png, output_width=w, output_height=h)
def _rsvg(svg, png, w, h): subprocess.run(['rsvg-convert', '-w', str(w), '-h', str(h), svg, '-o', png], check=True, capture_output=True)
def _ink(svg, png, w, h): subprocess.run(['inkscape', svg, '-w', str(w), '-h', str(h), '-o', png], check=True, capture_output=True)

def converte(svg, png, w=1080, h=1920):
    for f in (_cairo, _rsvg, _ink, _chrome):
        try:
            f(svg, png, w, h)
            if os.path.exists(png) and os.path.getsize(png) > 2000: return True
        except Exception: pass
    return False

def salva(g, bg, base, w=1080, h=1920):
    svg = base + '.svg'
    open(svg, 'w', encoding='utf-8').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="{bg}"></rect>{g}</svg>')
    if converte(svg, base + '.png', w, h): os.remove(svg); return base + '.png'
    return svg

if __name__ == '__main__':
    d = json.load(open(sys.argv[1], encoding='utf-8')); out = sys.argv[2] if len(sys.argv) > 2 else 'telas'; os.makedirs(out, exist_ok=True)
    fs, i = [], -1
    for n, bg, g in monta(d, Curvas()):
        i += not n.endswith('-b') and n != 'arquivos'  # versão B e arquivos dividem o número da tela anterior
        fs.append(salva(g, bg, os.path.join(out, f'{i:02d}{"b" if n == "arquivos" else ""}-{n}')))
    print('\n'.join(fs))
    if fs[0].endswith('.svg'): print('AVISO: sem conversor de imagem. Tente: pip install cairosvg')
