"""Paleta, personagens e texto em curvas da retrospectiva. Só usa fontTools."""
import math, os, re
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

LI,TO,PK,CO,IN,MI='#D8FF3A','#FF4A26','#FFA6DE','#2432FF','#160F1F','#FFF7E8'
def pol(n,r1,r2,cx=100,cy=94,rot=0):
    return 'M'+' L'.join(f'{cx+(r1 if i%2==0 else r2)*math.sin(rot+math.pi*i/n):.1f} {cy-(r1 if i%2==0 else r2)*math.cos(rot+math.pi*i/n):.1f}' for i in range(2*n))+' Z'

B1='<path d="M46 14 H154 Q188 14 188 48 V140 Q188 174 154 174 H46 Q12 174 12 140 V48 Q12 14 46 14 Z"@></path><path d="M54 160 L30 204 L100 170 Z"@></path>'
B0='<path d="M10 94 a90 84 0 1 0 180 0 a90 84 0 1 0 -180 0 Z"@></path><path d="M52 156 L28 202 L98 172 Z"@></path>'
def el(d,f='none',st=None,w=9): return f'<path d="{d}" fill="{f}"'+(f' stroke="{st}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if st else '')+'></path>'
def ci(x,y,r,f,st=None,w=8): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"'+(f' stroke="{st}" stroke-width="{w}"' if st else '')+'></circle>'
def heart(x,y,k,f): return f'<path transform="translate({x} {y}) scale({k})" d="M0 9 C-5 -4 -22 -3 -22 -18 C-22 -31 -6 -33 0 -21 C6 -33 22 -31 22 -18 C22 -3 5 -4 0 9 Z" fill="{f}"></path>'
def base(b,c): return b.replace('@',f' fill="{c}"')
eyes=ci(70,96,9,IN)+ci(130,96,9,IN)
smile=el('M74 128 Q100 150 126 128',st=IN)
def ch(k):
    if k=='mozao': return el('M8 96 Q-4 -10 100 -10 Q204 -10 192 96 L190 150 Q100 160 10 150 Z',CO)+base(B0,PK)+el('M14 78 Q30 4 104 6 Q176 8 186 78 Q140 62 116 30 Q80 74 14 78 Z',CO)+heart(68,112,.95,TO)+heart(132,112,.95,TO)+el('M76 134 Q100 160 124 134 Z',IN,IN,6)+ci(40,130,10,TO)+ci(160,130,10,TO)
    if k=='prata': return ci(100,-8,30,TO)+base(B0,LI)+el('M12 82 Q20 6 100 8 Q180 6 188 82 Q100 30 12 82 Z',TO)+ci(68,98,25,MI,IN,8)+ci(132,98,25,MI,IN,8)+el('M93 98 H107',st=IN,w=8)+ci(72,100,8,IN)+ci(136,100,8,IN)+el('M80 142 Q100 154 120 142',st=IN)
    if k=='carimbada': return base(B1,TO)+el('M8 66 Q8 -8 100 -8 Q192 -8 192 66 Z',CO)+el('M96 66 V50 H214 Q214 72 190 72 H96 Z',IN)+ci(66,98,9,IN)+ci(130,98,9,IN)+el('M60 122 H140 Q136 158 100 158 Q64 158 60 122 Z',MI,IN,7)
    if k=='rajada': return el('M14 60 L4 10 L42 26 L56 -16 L88 14 L112 -18 L132 14 L166 -10 L166 30 L200 22 L186 70 Z',IN)+base(B1,PK)+el('M14 58 Q20 14 60 16 H140 Q182 14 186 58 L156 44 L130 58 L100 42 L70 58 L44 44 Z',IN)+ci(64,82,9,IN)+ci(136,82,9,IN)+f'<ellipse cx="100" cy="130" rx="38" ry="30" fill="{IN}"></ellipse>'+el('M76 146 Q100 126 124 146 Q100 166 76 146 Z',TO)
    if k=='pingue': return base(B0,CO)+el('M12 78 Q28 6 100 6 Q172 6 188 78 Z',LI)+f'<rect x="8" y="58" width="184" height="24" rx="6" fill="{TO}"></rect>'+ci(70,106,9,MI)+el('M118 106 q12 -12 24 0',st=MI)+el('M74 134 Q100 156 126 134',st=MI)
    if k=='sol': return base(B0,CO)+el('M26 74 H92 V92 Q92 116 60 116 Q28 116 26 92 Z',IN)+el('M108 74 H174 V92 Q172 116 140 116 Q108 116 108 92 Z',IN)+el('M26 80 H174',st=IN,w=12)+el('M70 136 Q100 158 130 136',st=MI)
    if k=='fantasma': return el('M22 190 V90 Q22 4 100 4 Q178 4 178 90 V190 L152 166 L126 190 L100 166 L74 190 L48 166 Z',MI)+f'<ellipse cx="76" cy="84" rx="13" ry="18" fill="{IN}"></ellipse><ellipse cx="130" cy="84" rx="13" ry="18" fill="{IN}"></ellipse>'+ci(81,78,5,MI)+ci(135,78,5,MI)+el('M92 122 q12 10 24 0',st=IN,w=7)
    if k=='sindico': return base(B1,TO)+el('M54 78 L82 88 M146 78 L118 88',st=IN)+ci(72,102,8,IN)+ci(128,102,8,IN)+el('M96 124 L176 96 V170 L96 146 Z',LI,IN,7)+el('M192 112 L212 104 M194 134 H216 M192 156 L212 164',st=IN,w=8)
    if k=='casal': return f'<g transform="translate(-8 8) scale(.78)">{base(B0,MI)}{eyes}{smile}</g><g transform="translate(208 34) scale(-.78 .78)">{base(B0,CO)}{ci(70,96,9,MI)}{ci(130,96,9,MI)}{el("M74 128 Q100 150 126 128",st=MI)}</g>'+heart(100,22,1.1,TO)
    if k=='podcaster': return base(B0,CO)+el('M14 96 Q14 -4 100 -4 Q186 -4 186 96',st=IN,w=15)+f'<rect x="-4" y="74" width="34" height="58" rx="15" fill="{TO}"></rect><rect x="170" y="74" width="34" height="58" rx="15" fill="{TO}"></rect>'+ci(70,90,9,MI)+ci(130,90,9,MI)+f'<ellipse cx="100" cy="128" rx="17" ry="20" fill="{MI}"></ellipse>'
    if k=='figurinha': return f'<path d="{pol(9,100,82)}" fill="{MI}"></path><path d="{pol(9,86,70)}" fill="{TO}"></path>'+el('M50 92 l16 -14 l16 14 M118 92 l16 -14 l16 14',st=IN)+el('M66 114 H134 Q130 148 100 148 Q70 148 66 114 Z',IN)+el('M82 134 H118 V158 Q118 172 100 172 Q82 172 82 158 Z',PK)
    if k=='vacuo': return el('M46 14 H154 Q188 14 188 48 V140 Q188 174 154 174 H90 L30 204 L52 174 H46 Q12 174 12 140 V48 Q12 14 46 14 Z','none',IN,9).replace('stroke-linecap','stroke-dasharray="22 16" stroke-linecap')+ci(66,94,12,IN)+ci(100,94,12,IN)+ci(134,94,12,IN)
    if k=='monologo': return base(B1,LI)+ci(66,56,9,IN)+ci(134,56,9,IN)+f'<rect x="36" y="82" width="128" height="76" rx="34" fill="{IN}"></rect>'+el('M56 106 H144 M56 122 H144 M56 138 H112',st=MI,w=7)
    if k=='coruja': return el('M20 60 L22 0 L66 22 H134 L178 0 L180 60 V120 Q180 184 100 184 Q20 184 20 120 Z',IN)+ci(66,82,33,LI)+ci(134,82,33,LI)+ci(70,84,14,IN)+ci(130,84,14,IN)+el('M88 104 H112 L100 128 Z',TO)+el('M62 146 q12 10 24 0 M114 146 q12 10 24 0',st=PK,w=7)
    if k=='galo': return ci(74,16,20,TO)+ci(104,6,22,TO)+ci(134,18,19,TO)+base(B0,MI)+ci(70,86,9,IN)+ci(130,86,9,IN)+el('M76 104 L100 96 L124 104 L100 132 Z',LI,IN,6)+el('M88 134 Q84 168 100 168 Q116 168 112 134 Z',TO)
    if k=='sumido': return '<g opacity=".999">'+base(B0,MI)+'</g>'+el('M56 84 l24 24 m0 -24 l-24 24 M120 84 l24 24 m0 -24 l-24 24',st=IN)+el('M76 140 H124',st=IN)+el('M100 -6 Q176 -6 190 60',st=IN,w=8)+el('M150 0 q24 -18 20 12 q-6 14 -20 -12 M176 28 q26 -10 18 16 q-10 10 -18 -16',st=IN,w=6)
    if k=='borboleta': return el('M96 96 Q30 -20 2 40 Q-10 96 96 104 Z',TO)+el('M104 96 Q170 -20 198 40 Q210 96 104 104 Z',TO)+el('M96 104 Q16 110 30 160 Q60 196 98 118 Z',CO)+el('M104 104 Q184 110 170 160 Q140 196 102 118 Z',CO)+f'<rect x="86" y="54" width="28" height="118" rx="14" fill="{IN}"></rect>'+ci(100,58,26,LI)+ci(91,56,5,IN)+ci(109,56,5,IN)+el('M91 68 q9 7 18 0',st=IN,w=5)+el('M90 34 Q84 10 68 8 M110 34 Q116 10 132 8',st=IN,w=6)
    # grupos
    if k=='g_zen': return base(B0,TO)+el('M100 60 Q124 92 100 130 Q76 92 100 60 Z',LI)+el('M58 76 Q96 88 98 132 Q58 128 58 76 Z',PK)+el('M142 76 Q104 88 102 132 Q142 128 142 76 Z',PK)+el('M34 108 Q74 104 96 136 Q56 152 34 108 Z M166 108 Q126 104 104 136 Q144 152 166 108 Z',MI)
    if k=='g_predio': return base(B1,PK)+f'<rect x="60" y="34" width="80" height="122" fill="{CO}"></rect>'+''.join(f'<rect x="{x}" y="{y}" width="16" height="16" fill="{LI if (x+y)%3 else TO}"></rect>' for x in (70,92,114) for y in (44,68,92))+f'<rect x="88" y="124" width="24" height="32" fill="{IN}"></rect>'
    if k=='g_foguete': return base(B1,LI)+el('M100 24 Q140 60 126 122 H74 Q60 60 100 24 Z',CO)+ci(100,74,15,MI)+el('M74 90 L46 128 L76 122 Z M126 90 L154 128 L124 122 Z',IN)+el('M84 128 H116 L100 164 Z',TO)
    if k=='g_sol': return base(B0,CO)+ci(100,82,32,LI)+''.join(f'<rect x="95" y="22" width="10" height="18" rx="5" fill="{LI}" transform="rotate({a} 100 82)"></rect>' for a in range(-90,91,30))+el('M14 116 L62 82 L100 118 L136 90 L186 116 Q170 178 100 178 Q30 178 14 116 Z',PK)
    if k=='g_rpg': return base(B1,MI)+el('M100 28 L158 62 V126 L100 160 L42 126 V62 Z',TO,IN,7)+el('M100 28 L66 112 H134 Z M66 112 L42 62 M134 112 L158 62 M66 112 L100 160 L134 112',st=IN,w=7)+ci(100,96,7,MI)

    if k=='campeao': return base(B0,PK)+el('M40 34 L30 -18 L66 6 L100 -26 L134 6 L170 -18 L160 34 Z',TO,IN,7)+el('M70 74 l7 15 16 2 -12 11 4 16 -15 -8 -15 8 4 -16 -12 -11 16 -2 Z M130 74 l7 15 16 2 -12 11 4 16 -15 -8 -15 8 4 -16 -12 -11 16 -2 Z',IN)+el('M70 132 H130 Q126 162 100 162 Q74 162 70 132 Z',MI,IN,7)
    if k=='mozao2': return base(B0,PK)+el('M14 84 Q0 -8 92 -10 Q196 -14 186 84 Q172 48 120 50 Q60 54 48 40 Q36 60 14 84 Z',CO)+heart(68,112,.95,TO)+heart(132,112,.95,TO)+el('M76 134 Q100 160 124 134 Z',IN,IN,6)+ci(40,130,10,TO)+ci(160,130,10,TO)
    if k=='g_casa': return base(B1,TO)+el('M38 92 L100 38 L162 92 V154 H38 Z',MI,IN,7)+heart(100,122,1.05,PK)
    if k=='g_mala': return base(B1,CO)+el('M78 62 V44 H122 V62',st=LI,w=10)+'<rect x="40" y="62" width="120" height="84" rx="12" fill="'+LI+'"></rect><rect x="40" y="96" width="120" height="9" fill="'+IN+'"></rect><rect x="89" y="88" width="22" height="26" rx="5" fill="'+IN+'"></rect>'
    if k=='g_brinde': return base(B0,LI)+f'<g transform="rotate(-14 70 100)"><path d="M46 58 H92 V138 Q92 148 82 148 H56 Q46 148 46 138 Z" fill="{TO}"></path><path d="M42 48 H96 V70 H42 Z" fill="{MI}"></path></g><g transform="rotate(14 130 100)"><path d="M108 58 H154 V138 Q154 148 144 148 H118 Q108 148 108 138 Z" fill="{CO}"></path><path d="M104 48 H158 V70 H104 Z" fill="{MI}"></path></g>'
    if k=='g_bola': return base(B1,LI)+ci(100,94,56,MI,IN,8)+f'<path d="{pol(5,24,19.4,100,94)}" fill="{IN}"></path>'+el('M100 70 V40 M123 87 L152 78 M114 113 L132 138 M86 113 L68 138 M77 87 L48 78',st=IN,w=7)
    if k=='g_livro': return base(B1,PK)+el('M100 58 Q68 36 34 48 V136 Q68 126 100 146 Q132 126 166 136 V48 Q132 36 100 58 Z',MI,IN,7)+el('M100 58 V144 M52 72 Q70 68 84 78 M52 94 Q70 90 84 100 M148 72 Q130 68 116 78 M148 94 Q130 90 116 100',st=IN,w=6)
    if k=='a_foto': return base(B1,CO)+el('M70 54 L80 36 H120 L130 54 H150 Q164 54 164 68 V130 Q164 144 150 144 H50 Q36 144 36 130 V68 Q36 54 50 54 Z',MI,IN,7)+ci(100,98,29,TO,IN,7)+ci(100,98,11,LI)
    if k=='a_audio': return base(B0,LI)+''.join(f'<rect x="{x}" y="{94-h/2}" width="13" height="{h}" rx="6.5" fill="{c}"></rect>' for x,h,c in [(38,34,IN),(60,74,IN),(82,48,TO),(104,98,TO),(126,58,IN),(148,30,IN)])
    if k=='a_video': return base(B1,TO)+f'<rect x="34" y="42" width="132" height="104" rx="18" fill="{IN}"></rect>'+el('M82 66 L130 94 L82 122 Z',LI,LI,8)
    if k=='a_arquivo': return base(B0,MI)+el('M62 34 H116 L144 62 V146 Q144 154 136 154 H62 Q54 154 54 146 V42 Q54 34 62 34 Z',CO,IN,7)+el('M116 34 V62 H144',PK,IN,7)+el('M74 90 H124 M74 110 H124 M74 130 H104',st=MI,w=7)
    if k=='g_geral': return base(B1,CO)+ci(62,94,14,LI)+ci(100,94,14,PK)+ci(138,94,14,MI)

    raise KeyError(k)

_D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
_F = {}
def fonte(n):
    if n not in _F:
        f = TTFont(os.path.join(_D, n + '.ttf'))
        _F[n] = (f, f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm, f['hhea'].ascent, -f['hhea'].descent)
    return _F[n]

def limpa(t, n='texto-700'):
    """Tira emoji e tudo que a fonte não desenha."""
    c = fonte(n)[2]
    return re.sub(r'\s+', ' ', ''.join(x for x in t if ord(x) in c)).strip()

def largura(t, s, n, ls=0):
    f, g, c, u, a, d = fonte(n)
    return sum(g[c[ord(x)]].width * s / u + ls for x in t if ord(x) in c)

def ajusta(t, s, maxw, n='titulo', ls=-.03):
    w = largura(t, s, n, s * ls)
    return s if w <= maxw else s * maxw / w

def quebra(t, s, w, n):
    out = []
    for par in t.split('\n'):
        l = ''
        for p in par.split():
            if l and largura(l + ' ' + p, s, n) > w: out.append(l); l = p
            else: l = (l + ' ' + p).strip()
        out.append(l)
    return out

class Curvas:
    """Desenha tudo como SVG sem depender de fonte instalada."""
    def _t(self, t, x, y, s, n, cor, ls=0, lh=1):
        f, g, c, u, a, d = fonte(n); k = s / u
        by = y + s * lh / 2 + (a - d) * k / 2; ds = []
        for q in t:
            if ord(q) not in c: continue
            pen = SVGPathPen(g, ntos=lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')); gl = g[c[ord(q)]]
            gl.draw(TransformPen(pen, (k, 0, 0, -k, x, by))); ds.append(pen.getCommands()); x += gl.width * k + ls
        return f'<path d="{"".join(ds)}" fill="{cor}"></path>'
    def big(self, t, x, y, s, c, ls=-.03, maxw=960):
        s = ajusta(t, s, maxw, 'titulo', ls); return self._t(t, x, y, s, 'titulo', c, s * ls)
    def tx(self, t, x, y, s, c, w=936, peso=700, centro=False):
        n = f'texto-{peso}'
        return ''.join(self._t(l, x + ((w - largura(l, s, n)) / 2 if centro else 0), y + i * s * 1.15, s, n, c, 0, 1.15) for i, l in enumerate(quebra(t, s, w, n)))
    def tag(self, t, x, y, z, bg=IN, c=MI, rot=0, maxw=440):
        z0 = z; z = ajusta(t, z, maxw - z * .9, 'texto-700', 0); w = largura(t, z, 'texto-700') + z * .9; h = z * 1.46
        return f'<g transform="rotate({rot} {x + w / 2:.0f} {y + h / 2:.0f})"><rect x="{x}" y="{y}" width="{w:.0f}" height="{h:.0f}" rx="{h / 2:.0f}" fill="{bg}"></rect>' + self._t(t, x + z * .45, y + z * .18, z, 'texto-700', c, 0, 1.1) + '</g>'
    def P(self, k, x, y, z, rot=0, nome=''):
        return f'<g transform="translate({x} {y}) rotate({rot} {z / 2} {z / 2}) scale({z / 232:.4f}) translate(16 26)">{ch(k)}</g>'
    def foto(self, arq, x, y, z):
        """Foto recortada em círculo; None se não der para abrir."""
        try:
            import base64, io
            from PIL import Image, ImageDraw, ImageOps
            i = ImageOps.fit(ImageOps.exif_transpose(Image.open(arq)).convert('RGB'), (480, 480)); ma = Image.new('L', (960, 960)); ImageDraw.Draw(ma).ellipse((2, 2, 957, 957), fill=255); i.putalpha(ma.resize((480, 480))); o = io.BytesIO(); i.save(o, 'PNG')
            return f'<image x="{x}" y="{y}" width="{z}" height="{z}" xmlns:xlink="http://www.w3.org/1999/xlink" xlink:href="data:image/png;base64,{base64.b64encode(o.getvalue()).decode()}"></image>'
        except Exception as e: print(f'AVISO: foto {arq} não abriu ({e}); usei a carinha.'); return None
    def art(self, s): return s
