"""Composição das telas 1080x1920. monta(dados, B) devolve [(nome, fundo, svg)]."""
import math
from desenho import LI, TO, PK, CO, IN, MI, ajusta, heart, largura

TIPOS = {
    'fantasma': ('Fantasma', 'lê tudo, não fala nada'), 'sindico': ('Síndico', 'comanda os grupos'),
    'casal': ('Modo casal', 'só fala com uma pessoa'), 'podcaster': ('Podcaster', 'responde tudo em áudio'),
    'figurinha': ('Figurinha', 'pra que usar palavras?'), 'vacuo': ('Vácuo', 'deixa todo mundo no lido'),
    'monologo': ('Monólogo', 'manda muito, recebe pouco'), 'coruja': ('Coruja', 'vive de madrugada'),
    'galo': ('Galo', 'bom dia às 6h em ponto'), 'sumido': ('Sumido', 'aparece de vez em quando'),
    'borboleta': ('Borboleta', 'conversa com meio mundo'), 'pingue': ('Pingue-pongue', 'vai uma, volta uma')}
DIAS = ['segunda', 'terça', 'quarta', 'quinta', 'sexta', 'sábado', 'domingo']
m = lambda n: f'{n:,}'.replace(',', '.')
pl = lambda n, s, p: f'{m(n)} {s if n == 1 else p}'


def capa(B, ano, largo=False):
    conf = ''.join(heart(x, y, k, c) for x, y, k, c in ([(975, 250, 2, TO), (820, 262, 1.2, PK)] if not largo else [(890, 150, 1.8, PK), (1830, 130, 2, TO), (840, 900, 1.3, MI)]))
    if largo:  # 1920x1080
        g = B.art(f'<path d="M930 250 Q930 130 1050 130 H2000 V1100 H1130 L950 1210 L1000 1100 Q930 1090 930 980 Z" fill="{LI}"></path>' + conf)
        for a in [('borboleta', 1010, 190, 230, -10), ('coruja', 1270, 150, 250, 6), ('galo', 1560, 170, 250, -6), ('figurinha', 1000, 430, 270, 8), ('mozao', 1255, 380, 390, -5), ('podcaster', 1630, 420, 290, 8), ('sindico', 980, 730, 300, -6), ('rajada', 1290, 740, 310, 5), ('fantasma', 1600, 700, 340, -4)]: g += B.P(*a)
        g += B.big('O seu', 90, 180, 120, MI) + B.big(ano, 80, 300, 330, LI, ls=-.05, maxw=800) + B.big('no WhatsApp', 90, 590, 104, MI, maxw=780) + B.big('agora.', 90, 710, 120, PK)
        return g + B.tag('feito com Claude', 92, 900, 46, MI, IN)
    g = B.art(f'<path d="M-40 960 Q-40 840 80 840 H1000 Q1120 840 1120 960 V2000 H-40 Z M150 850 L90 740 L330 850 Z" fill="{LI}"></path>' + conf)
    for a in [('coruja', 40, 890, 270, -8), ('borboleta', 400, 850, 260, 6), ('galo', 760, 880, 280, 8), ('podcaster', -40, 1140, 330, 6), ('figurinha', 770, 1140, 330, -8), ('mozao', 270, 1080, 540, -4),
              ('sindico', -30, 1500, 380, -5), ('fantasma', 700, 1470, 420, 6), ('rajada', 330, 1610, 400, 4)]: g += B.P(*a)
    g += B.big('O seu', 66, 226, 118, MI) + B.big(ano, 52, 320, 420, LI, ls=-.05, maxw=976) + B.big('no WhatsApp', 66, 660, 82, MI) + B.big('agora.', 66 + int(largura('no WhatsApp', 82, 'titulo', -82 * .03)) + 26, 660, 82, PK)
    return g + B.tag('feito com Claude', 330, 1560, 52, MI, IN, rot=-3)


def monta(d, B):
    F = []; per = d['periodo']; pe = lambda c: B.tx(f'Meu zap, {per}', 72, 1560, 36, c)
    add = lambda n, bg, g: F.append((n, bg, g))
    p = d['pessoas']; g_ = d['grupos']; n1 = p[0] if p else None
    rosto1 = ('mozao2' if d.get('mozao_cabelo') == 'curto' else 'mozao') if d.get('mozao') else 'campeao'

    add('capa', CO, capa(B, d['ano']))

    n = m(d['dias_total'])
    s = B.art(f'<path d="M-60 1010 Q-60 900 60 900 H760 Q890 900 890 1030 V1250 Q890 1380 760 1380 H250 L110 1500 L130 1380 H60 Q-60 1380 -60 1260 Z" fill="{PK}"></path><path d="M1140 1420 Q1140 1300 1020 1300 H400 Q270 1300 270 1430 V1660 Q270 1790 400 1790 H860 L1010 1930 L985 1790 H1020 Q1140 1790 1140 1670 Z" fill="{CO}"></path>')
    s += B.tx(f'Meu zap, {per}', 72, 236, 44, IN) + B.big(n, 52, 300 + (460 - ajusta(n, 460, 690, ls=-.05)) / 2, 460, IN, ls=-.05, maxw=690) + B.big('dias de zap', 68, 738, 122, IN)
    s += B.big(m(d['recebidas']), 68, 970, 190, IN, maxw=770) + B.tx('mensagens chegaram', 74, 1172, 52, IN) + B.big(m(d['enviadas']), 340, 1390, 190, MI, maxw=690) + B.tx('saíram de mim', 346, 1592, 52, MI, w=640)
    add('abertura', LI, s + B.P(rosto1, 772, 320, 262, 8))

    t = [(k, v) for k, v in sorted(d['tipos'].items(), key=lambda x: -x[1]) if v]
    verbo = {'textos': 'escrever', 'áudios': 'falar', 'imagens': 'mostrar', 'figurinhas': 'colar', 'vídeos': 'filmar', 'mídias': 'mostrar', 'arquivos': 'anexar', 'ligações': 'ligar'}
    if t:
        s = B.big('Sou de', 68, 240, 128, MI) + B.big(verbo.get(t[0][0], 'zap'), 68, 370, 128, LI)
        P4 = [f'<path d="M72 620 Q72 560 132 560 H948 Q1008 560 1008 620 V1000 Q1008 1060 948 1060 H300 L170 1170 L186 1060 H132 Q72 1060 72 1000 Z" fill="{LI}"></path>',
              f'<path d="M530 1140 Q530 1100 570 1100 H968 Q1008 1100 1008 1140 V1290 Q1008 1330 968 1330 H900 L960 1390 L840 1330 H570 Q530 1330 530 1290 Z" fill="{PK}"></path>',
              f'<path d="M72 1246 Q72 1210 108 1210 H454 Q490 1210 490 1246 V1364 Q490 1400 454 1400 H190 L120 1456 L132 1400 H108 Q72 1400 72 1364 Z" fill="{TO}"></path>',
              f'<path d="M530 1446 Q530 1410 566 1410 H904 Q940 1410 940 1446 V1514 Q940 1550 904 1550 H650 L590 1600 L602 1550 H566 Q530 1550 530 1514 Z" fill="{MI}"></path>']
        s += B.art(''.join(P4[:len(t)])) + B.big(m(t[0][1]), 112, 650, 238, IN, ls=-.05, maxw=850) + B.tx(f'{t[0][0]}, {round(100 * t[0][1] / d["enviadas"])}% do que mandei', 122, 914, 56, IN)
        for (k, v), (x, y, z, mw) in zip(t[1:4], [(568, 1132, 100, 300), (106, 1238, 88, 260), (560, 1426, 72, 200)]):
            zz = ajusta(m(v), z, mw); s += B.big(m(v), x, y, z, IN, maxw=mw)
            if z > 72: s += B.tx(k if v > 1 else k[:-1], x + 4, y + z + 2, 44, IN)
            else: s += B.tx(k if v > 1 else k[:-1], x + largura(m(v), zz, 'titulo', -zz * .03) + 18, y + 18, 38, IN)
        if d.get('figurinhas_recebidas'): s += B.tx(f'E recebi {pl(d["figurinhas_recebidas"], "figurinha", "figurinhas")} de volta', 72, 1490, 44, MI, w=430)
        add('mensagens', CO, s)

    if any(sum(v) for v in d.get('midias', {}).values()): add('arquivos', PK, arquivos(B, d) + pe(IN))

    if n1:
        q = n1['env'] / max(1, d['enviadas']); f = f'1 em cada {round(1 / q)}' if 0 < q < .42 else f'{round(q * 100)} em cada 100'
        quem = 'Meu mozão' if d.get('mozao') else (n1['nome'] if n1['nome'] else 'Uma mesma pessoa')
        s = B.art(''.join(heart(x, y, k, c) for x, y, k, c in [(110, 760, 2.2, PK), (980, 700, 3, LI), (960, 1210, 2, PK), (90, 1230, 2.8, MI), (1010, 960, 1.5, MI)])) if d.get('mozao') else ''
        s += B.tx(f'{quem} levou', 72, 240, 56, IN) + B.big(f, 66, 312, 130, MI) + B.tx('mensagens que eu mandei', 72, 468, 56, IN) + B.P(rosto1, 200, 580, 680, -4)
        r = n1['nome'] or ('mozão' if d.get('mozao') else 'número 1')
        s += B.tag(r, 400 if len(r) < 9 else 310, 1222, 74, rot=-4, maxw=560)
        for v, r, x, mw in [(n1['env'], 'minhas', 68, 310), (n1['rec'], 'de volta', 410, 310), (n1['dias'], 'dias de papo', 752, 260)]: s += B.big(m(v), x, 1400, 116, MI, maxw=mw) + B.tx(r, x + 6, 1524, 46, IN)
        add('numero-1', TO, s)

    if len(p) >= 2:
        s = B.big(f'Meu top {len(p[:5])}', 66, 240, 140, IN) + B.tx('mensagens trocadas, ida e volta', 72, 398, 50, IN) + B.P(rosto1, 72, 486, 360, -5) + B.big(m(n1['env'] + n1['rec']), 500, 560, 190, TO, ls=-.05, maxw=510)
        r = n1['nome'] or ('mozão' if d.get('mozao') else '')
        if r and not n1.get('oculto'): s += B.tag(r, 506, 768, 46, maxw=500)
        for i, x_ in enumerate(p[1:5]):
            x = 72 + (i % 2) * 490; y = (930 if len(p) > 3 else 1040) + (i // 2) * 310
            s += B.P(x_['rosto'], x, y, 200, [4, -4, -3, 4][i]) + B.big(m(x_['env'] + x_['rec']), x + 222, y + 48, 92, IN, ls=-.05, maxw=226)
            r = x_['nome'] or ('' if x_.get('oculto') else x_['apelido'])
            if r: s += B.tag(r, x, y + 212, 36)
        add('top-5', MI, s + pe(IN))
        add('top-5-b', MI, barras(B, p[:5], d, rosto1) + pe(IN))

    if d.get('grupos_total', len(g_)) >= 6:
        N = d.get('grupos_total', len(g_)); on = d.get('grupos_respondidos', sum(1 for g in g_ if g['env']))
        s = B.big(f'{N} grupos', 66, 240, 150, IN) + B.big('falaram comigo', 68, 400, 96, IN) + B.tx(f'Eu respondi em {on}' if on < N else 'Eu respondi em todos', 72, 520, 64, CO)
        c = next(c for c in (2, 3, 4, 5, 6, 7, 8, 10, 12, 14) if math.ceil(N / c) * (936 / c) * .92 <= 800); W = 936 / c; rows = math.ceil(N / c)
        marc = {round((i + .5) * N / on - .5) for i in range(on)} if on else set(); b = ''
        for i in range(N):
            r, q = divmod(i, c); x = 72 + q * W + ((c - (N - r * c)) * W / 2 if r == rows - 1 else 0); y = 640 + r * W * .92; k = W / 118; a = i in marc
            b += f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.3f})"><path d="M20 4 H88 Q104 4 104 20 V66 Q104 82 88 82 H44 L18 104 L24 82 H20 Q4 82 4 66 V20 Q4 4 20 4 Z" fill="{CO if a else IN}"></path>' + (f'<path d="M30 44 l16 16 l32 -34" fill="none" stroke="{LI}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"></path>' if a else f'<rect x="22" y="36" width="64" height="14" fill="{PK}"></rect>') + '</g>'
        add('grupos', PK, s + B.art(b) + B.tx(f'{m(d["grupos_recebidas"])} mensagens deles, {pl(d["grupos_enviadas"], "minha", "minhas")}', 72, 1476, 54, IN) + pe(IN))

    if len(g_) >= 2:
        s = B.big('Os grupos', 66, 240, 130, MI) + B.big('mais barulhentos', 68, 376, 94, LI); mx = max(g['env'] + g['rec'] for g in g_[:5]) or 1
        for i, g in enumerate(g_[:5]):
            y = 516 + (5 - len(g_[:5])) * 90 + i * 206; v = g['env'] + g['rec']; w = max(210, int(560 * v / mx)); c = [TO, PK, LI, CO, MI][i]
            s += B.P(g['icone'], 64, y, 176, [-5, 4, -4, 5, -4][i]) + B.tx(g['rotulo'], 274, y + 8, 42, MI, w=740)
            s += B.art(f'<path d="M{320} {y + 66} H{270 + w - 50} a50 50 0 0 1 0 100 H278 a8 8 0 0 1 -8 -8 V{y + 116} a50 50 0 0 1 50 -50 Z" fill="{c}"></path>')
            s += B.big(m(v), 300, y + 82, 66, MI if c == CO else IN, ls=-.04, maxw=w - 60) + B.tx(f'eu: {m(g["env"])}' if g['env'] else 'eu: nada', 288 + w, y + 92, 42, MI, w=240)
        add('grupos-barulhentos', IN, s + pe(MI))

    H = d['horas']; mx = max(H) or 1; pico = H.index(max(H)); s = ''; cx, cy = 540, 970
    for h, v in enumerate(H):
        a = 2 * math.pi * (h - 12) / 24; r1 = 160; r2 = r1 + 14 + 225 * v / mx; w = .108; q = lambda r, t: f'{cx + r * math.sin(t):.1f} {cy - r * math.cos(t):.1f}'
        s += f'<path d="M{q(r1, a - w)} L{q(r2, a - w)} A{r2:.1f} {r2:.1f} 0 0 1 {q(r2, a + w)} L{q(r1, a + w)} A{r1} {r1} 0 0 0 {q(r1, a - w)} Z" fill="{TO if h == pico else IN}"></path>'
    tit = {12: 'Meio-dia', 0: 'Meia-noite'}.get(pico, f'Às {pico}h'); s = B.big(tit, 66, 240, 168, TO) + B.tx('é a hora em que eu mais escrevo', 72, 424, 54, IN) + B.art(s) + B.P('sol' if 6 <= pico < 19 else 'coruja', 412, 844, 256)
    # rótulos colados na ponta de cada barra
    for h in (0, 6, 12, 18):
        if h == 12 and H[12] > .7 * mx: s += B.tx('12h', 480, cy - 160 - 14 - 225 * H[12] / mx + 18, 40, MI if pico == 12 else LI, w=120, centro=True); continue
        r = 160 + 14 + 225 * H[h] / mx + 44; a = 2 * math.pi * (h - 12) / 24; s += B.tx(f'{h}h', cx + r * math.sin(a) - 60, cy - r * math.cos(a) - 23, 40, IN, w=120, centro=True)
    fr = f'{DIAS[d["semana"].index(max(d["semana"]))].capitalize()} é o dia mais falante.'; z = [h for h in range(24) if not H[h]]; run = []
    for h in z:
        run = run + [h] if run and h == run[-1] + 1 else [h]
        if len(run) >= 2: fim = run
    if any(h + 1 in z for h in z): fr += f' Das {fim[0]}h às {fim[-1] + 1}h, silêncio total.'
    add('relogio', LI, s + B.tx(fr, 72, 1442, 46, IN, w=930) + pe(IN))

    A = d['por_dia']; N = len(A); fal = sum(1 for v in A if v); mx = max(A) or 1; b = ''
    rows = max((7, 14, 21, 28), key=lambda r: min(72, 936 / math.ceil(N / r), 690 / r)); c = math.ceil(N / rows); W = 936 / max(1, c); Hh = min(98, 690 / rows); U = min(W, Hh)
    for i, v in enumerate(A):
        x = 72 + W / 2 + (i // rows) * W; y = 690 + (i % rows) * Hh; e = U * .2
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{U * (.08 + .43 * math.sqrt(v / mx)):.1f}" fill="{TO if v == mx else LI if v >= mx * .5 else PK}"></circle>' if v else f'<path d="M{x - e:.1f} {y - e:.1f} l{2 * e:.1f} {2 * e:.1f} m0 -{2 * e:.1f} l-{2 * e:.1f} {2 * e:.1f}" stroke="{MI}" stroke-width="{U * .11:.1f}" stroke-linecap="round"></path>'
    su = N - fal
    s = B.big(f'Falei em {fal}', 66, 240, 140, MI) + B.big(f'de {pl(N, "dia", "dias")}', 68, 386, 140, LI) + B.tx('Cada bolinha é um dia de zap', 72, 548, 50, MI) + B.art(b)
    s += B.tx(f'Recorde: {pl(mx, "mensagem", "mensagens")} em {d["recorde_dia"]}.', 72, 1424, 48, LI) + (B.tx(f'{"Os X são os" if su > 1 else "O X é o"} {su if su > 1 else ""} {"dias" if su > 1 else "dia"} em que eu sumi.'.replace('  ', ' '), 72, 1479, 48, MI) if su else B.tx('Não sumi nem um dia.', 72, 1479, 48, MI))
    add('dias', CO, s + pe(MI))

    k = d['tipo']; nome, _ = TIPOS[k]; azul = k in ('sindico', 'figurinha', 'borboleta')
    s = B.tx('No zap, eu sou', 72, 232, 56, MI if azul else IN) + B.big(nome, 64, 304, 160, LI if azul else MI) + B.P(k, 190, 500, 700)
    if k == 'fantasma':
        s += B.art(f'<g transform="translate(700 890) rotate(12 95 160)"><rect width="190" height="320" rx="30" fill="{IN}"></rect><rect x="16" y="30" width="158" height="250" rx="8" fill="{LI}"></rect>' + ''.join(f'<rect x="30" y="{y}" width="{w}" height="34" rx="14" fill="{CO}"></rect>' for y, w in [(50, 96), (98, 124), (146, 80), (194, 112)]) + '</g>')
        s += B.big('de grupo', 66, 1250, 130, MI) + B.tx(d['tipo_frase'], 72, 1410, 50, IN, w=900)
    else: s += B.tx(d['tipo_frase'], 72, 1310, 60, MI, w=930)
    add('personagem', CO if azul else TO, s + pe(MI if azul else IN))

    s = B.big('Qual é o seu?', 66, 236, 124, IN) + B.tx('Os 12 tipos de gente no zap', 72, 384, 54, CO)
    for i, (k, (t_, f)) in enumerate(TIPOS.items()):
        x = 60 + (i % 2) * 492; y = 474 + (i // 2) * 180; s += B.P(k, x, y, 140) + B.tx(t_, x + 162, y + 22, 44, IN, w=330) + B.tx(f, x + 162, y + 76, 31, IN, w=290, peso=500)
    add('os-12-tipos', PK, s + pe(IN))
    if d.get('convite'): add('faca-o-seu', CO, convite(B))
    return F


MIDIAS = [('imagens', 'Fotos', 'a_foto'), ('figurinhas', 'Figurinhas', 'figurinha'), ('áudios', 'Áudios', 'a_audio'), ('vídeos', 'Vídeos', 'a_video'), ('arquivos', 'Documentos', 'a_arquivo'), ('mídias', 'Fotos, áudios e afins', 'a_foto')]


def arquivos(B, d):
    """Quantas mídias foram e quantas vieram, por tipo, tudo na mesma escala."""
    L = [(t, i, *d['midias'][k]) for k, t, i in MIDIAS if sum(d['midias'].get(k, (0, 0)))]
    L = sorted(L, key=lambda x: -x[2] - x[3])[:5]; E, R = sum(x[2] for x in L), sum(x[3] for x in L); mx = max(max(x[2:]) for x in L)
    s = B.big(f'Mandei {m(E)}', 66, 236, 128, CO) + B.big(f'recebi {m(R)}', 68, 366, 128, IN) + B.tx('entre fotos, áudios, figurinhas e outros' if len(L) > 1 else 'entre fotos, áudios, vídeos e figurinhas', 72, 510, 46, IN)
    if len(L) == 1:  # exportação que só diz "mídia oculta", ou um tipo só
        for ic, x, y, z, a in [('a_foto', 70, 640, 330, -7), ('figurinha', 420, 610, 270, 6), ('a_audio', 720, 660, 290, -4), ('a_video', 230, 960, 250, 6), ('a_arquivo', 590, 940, 270, -6)] if L[0][1] == 'a_foto' and 'mídias' in d['midias'] else [(L[0][1], 270, 590, 540, -5)]: s += B.P(ic, x, y, z, a)
        for v, y, c, t in [(E, 1260, CO, 'mandei'), (R, 1372, IN, 'recebi')]:
            w = max(150, 936 * v / mx); s += B.art(f'<rect x="72" y="{y}" width="{w:.0f}" height="92" rx="46" fill="{c}"></rect>')
            tx = f'{t} {m(v)}'; W = largura(tx, 42, 'texto-700') + 60; s += B.tx(tx, 104 if W < w else 72 + w + 18, y + 20, 42, MI if W < w else c, w=600)
        return s
    y0 = 604 + (5 - len(L)) * 84
    for i, (t, ic, e, r) in enumerate(L):
        y = y0 + i * 170; s += B.P(ic, 60, y, 150, [-5, 4, -4, 5, -4][i]) + B.tx(t, 236, y, 40, IN)
        for v, dy, c, r_ in [(e, 50, CO, 'mandei'), (r, 94, IN, 'recebi')]:
            w = max(14, 500 * v / mx) if v else 0
            if v: s += B.art(f'<rect x="236" y="{y + dy}" width="{w:.0f}" height="36" rx="{min(18, w / 2):.0f}" fill="{c}"></rect>')
            s += B.tx(f'{m(v)} {r_ if not i else ""}'.strip(), 236 + w + (14 if v else 0), y + dy - 3, 36, c, w=260)
    f = d['midias'].get('imagens', (0, 0)); g = d['midias'].get('figurinhas', (0, 0))
    if f[0] and f[1] / f[0] >= 1.5: z = f'Chegam {round(f[1] / f[0])} fotos para cada uma que mando.'
    elif f[1] and f[0] / f[1] >= 1.5: z = f'Mando {round(f[0] / f[1])} fotos para cada uma que chega.'
    elif sum(g): z = f'De cada 10 figurinhas trocadas, {round(10 * g[0] / sum(g))} são minhas.'
    else: z = ''
    return s + (B.tx(z, 72, 1484, 42, CO) if z else '')


def medalha(i, x, y, z):
    c, e = [('#FFC21A', '#E09A00'), ('#D3D8E0', '#9AA3B2'), ('#E08A4E', '#B4602A')][i]
    return f'<g transform="translate({x} {y}) scale({z / 100})"><path d="M22 0 H46 L60 44 H38 Z" fill="{TO}"></path><path d="M78 0 H54 L40 44 H62 Z" fill="{CO}"></path><circle cx="50" cy="72" r="35" fill="{c}" stroke="{IN}" stroke-width="6"></circle><circle cx="50" cy="72" r="23" fill="none" stroke="{e}" stroke-width="5"></circle></g>'


def barras(B, p, d, rosto1):
    """Top 5, versão B: barras com medalhas. Com foto, ninguém leva nome."""
    n = len(p); passo = 936 / n; bw = min(166, passo - 24); com_foto = any(x.get('foto') for x in p); mudo = com_foto or all(x.get('oculto') for x in p); base = 1480 if mudo else 1420; T = [x['env'] + x['rec'] for x in p]; cor = [TO, CO, LI, PK, IN]
    s = B.big(f'Meu top {n}', 66, 240, 140, IN) + B.tx('mensagens trocadas, ida e volta', 72, 398, 50, IN)
    for i, (x_, v) in enumerate(zip(p, T)):
        h = max(96, (690 if mudo else 630) * v / T[0]); cx = 72 + passo * (i + .5); x = cx - bw / 2; y = base - h; r = 176
        s += B.art(f'<path d="M{x:.0f} {base} V{y + 30:.0f} Q{x:.0f} {y:.0f} {x + 30:.0f} {y:.0f} H{x + bw - 30:.0f} Q{x + bw:.0f} {y:.0f} {x + bw:.0f} {y + 30:.0f} V{base} Z" fill="{cor[i]}"></path>')
        px, py = round(cx - r / 2), round(y - r - 14); f = B.foto(x_['foto'], px, py, r) if x_.get('foto') else None
        s += (B.art(f'<circle cx="{px + r / 2}" cy="{py + r / 2}" r="{r / 2 + 7}" fill="{cor[i]}"></circle>') + f) if f else B.P(rosto1 if i == 0 else x_['rosto'], px, py - 4, r)
        if i < 3: s += B.art(medalha(i, px + r - 62, py + r - 70, 92))
        z = ajusta(m(v), 60, bw - 18); w = largura(m(v), z, 'titulo', -z * .03); s += B.big(m(v), round(cx - w / 2), round(y + 26), 60, MI if cor[i] in (CO, IN) else IN, maxw=bw - 18)
        t = '' if com_foto else x_['nome'] or ('' if x_.get('oculto') else x_['apelido'] or ('mozão' if d.get('mozao') and i == 0 else ''))
        if t: s += B.tx(t, round(cx - passo / 2 + 4), base + 16, 34 if max(map(len, t.split())) < 10 else 29, IN, w=round(passo - 8), centro=True)
    s += B.art(f'<rect x="60" y="{base}" width="960" height="8" rx="4" fill="{IN}"></rect>')
    if n >= 4 and T[0] > sum(T[1:]):
        q = '' if com_foto else p[0]['nome']; q = q or ('Meu mozão' if d.get('mozao') and (com_foto or not p[0].get('oculto')) else 'O primeiro lugar'); s += B.tx(f'{q} rendeu mais papo que os outros {["", "", "", "três", "quatro"][n - 1]} juntos', 400, 620, 60, TO, w=600)
    return s


def convite(B):
    s = B.big('Faça o seu', 66, 236, 142, MI) + B.tx('Dá pra fazer só com o celular', 72, 396, 54, LI)
    for i, (k, c, t, x) in enumerate([('sindico', PK, 'Escolha', 'de 5 a 10 conversas, com grupos no meio'), ('podcaster', LI, 'Exporte', 'no WhatsApp: abra a conversa, menu, Exportar conversa, sem mídia'), ('mozao', TO, 'Anexe', 'os arquivos e a skill numa conversa com o Claude ou o Muse')]):
        y = 510 + i * 222; s += B.art(f'<rect x="72" y="{y}" width="936" height="196" rx="44" fill="{c}"></rect>') + B.P(['coruja', 'galo', 'pingue'][i], 92, y + 18, 156) + B.big(t, 276, y + 28, 58, IN) + B.tx(x, 278, y + 96, 36, IN, w=700)
    s += B.art(f'<path d="M116 1190 H964 Q1008 1190 1008 1234 V1450 Q1008 1494 964 1494 H250 L150 1560 L170 1494 H116 Q72 1494 72 1450 V1234 Q72 1190 116 1190 Z" fill="{MI}"></path>') + B.tx('E mande isto:', 112, 1216, 36, CO) + B.tx('Use a skill anexada e faça a minha retrospectiva do WhatsApp. Antes, me pergunte se quero fotos ou apelidos no top 5 e quem é meu mozão.', 112, 1268, 44, IN, w=850)
    return s
