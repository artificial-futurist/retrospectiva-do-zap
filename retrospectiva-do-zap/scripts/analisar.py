#!/usr/bin/env python3
"""Lê conversas exportadas do WhatsApp (.txt ou .zip) e grava dados.json.

python analisar.py ARQUIVOS... --eu "Meu Nome" [--ano 2026] [--mozao "Fulana"] [--cabelo longo|curto]
    [--nomes apelido|nome|oculto] [--nomear "Conversa=Texto na tela"]... [--grupo "Conversa=Rótulo|icone"]... [--foto "Conversa=arquivo.jpg"]... -o dados.json
Nada sai do computador onde roda: o texto das mensagens não é gravado, só contagens.
"""
import argparse, collections, datetime as dt, io, json, os, re, sys, unicodedata, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desenho import limpa

INV = dict.fromkeys(map(ord, '\u200e\u200f\u202a\u202b\u202c\ufeff'), None)
LIN = re.compile(r'^\[?(\d{1,4})[/.\-](\d{1,2})[/.\-](\d{2,4}),?\s+(\d{1,2}):(\d{2})(?::\d{2})?\s*([AaPp]\.?\s?[Mm]\.?)?\]?\s*(?:[-–]\s*)?(.*)$')
CRIPTO = re.compile(r'criptografia de ponta a ponta|end-to-end encrypted|protegidas com a criptografia', re.I)
sem = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c)).strip()

def tipo(t):
    s = sem(t)
    if re.search(r'\b(documento|document|arquivo).{0,12}(ocultad|omitid|omitted)', s) and 'midia' not in s or re.search(r'\.(pdf|docx?|xlsx?|pptx?|csv|txt|zip|apk)\b.{0,3}\((arquivo anexado|file attached)', s): return 'arquivos'
    if re.search(r'\b(audio|ptt)\b.{0,12}(ocultad|omitid|omitted)|ptt-\d|\.opus\b', s): return 'áudios'
    if re.search(r'(figurinha|sticker).{0,12}(ocultad|omitid|omitted)|stk-\d|\.webp\b.{0,3}\(', s): return 'figurinhas'
    if re.search(r'(imagem|foto|image|gif).{0,12}(ocultad|omitid|omitted)|img-\d.*\.(jpg|jpeg|png)', s): return 'imagens'
    if re.search(r'video.{0,12}(ocultad|omitid|omitted)|vid-\d.*\.mp4', s): return 'vídeos'
    if re.search(r'^<?(midia oculta|arquivo de midia oculto|media omitted|multimedia omitido)>?$', s): return 'mídias'
    return 'textos'

def abre(p):
    if p.lower().endswith('.zip'):
        with zipfile.ZipFile(p) as z:
            n = [i for i in z.namelist() if i.lower().endswith('.txt')]
            if not n: raise ValueError('zip sem .txt dentro')
            n = max(n, key=lambda i: z.getinfo(i).file_size); return z.read(n).decode('utf-8', 'replace')
    return open(p, encoding='utf-8', errors='replace').read()

def nome_conversa(p):
    n = os.path.splitext(os.path.basename(p))[0]
    n = re.sub(r'^(conversa do whatsapp com|whatsapp chat with|whatsapp chat -|conversa do whatsapp -|chat de whatsapp con)\s*', '', n, flags=re.I)
    return re.sub(r'\s*\(\d+\)$', '', n).replace('_', ' ').strip()

def le(p):
    brutas = []
    for l in abre(p).translate(INV).replace('\u202f', ' ').splitlines():
        x = LIN.match(l)
        if x: brutas.append(list(x.groups()))
    if not brutas: raise ValueError('nenhuma mensagem reconhecida')
    mdy = any(int(b[1]) > 12 for b in brutas) and not any(int(b[0]) > 12 for b in brutas if len(b[0]) < 3)
    msgs, criado = [], False
    for a, b, c, h, mi, ap, resto in brutas:
        if len(a) == 4: y, mo, d = int(a), int(b), int(c)
        else: d, mo, y = (int(b), int(a), int(c)) if mdy else (int(a), int(b), int(c))
        y += 2000 if y < 100 else 0; h = int(h)
        if ap: h = h % 12 + (12 if ap.lower().startswith('p') else 0)
        try: t = dt.datetime(y, mo, d, h, int(mi))
        except ValueError: continue
        if CRIPTO.search(resto): continue
        if ': ' not in resto and not resto.endswith(':'):
            criado |= bool(re.search(r'criou (o|este) grupo|created (this )?group|adicionou|entrou usando|added', resto, re.I)); continue
        au, _, tx = resto.partition(': '); msgs.append((t, au.strip(), tx))
    return msgs, criado

ICONES = [('g_casa', 'da família', r'famil|family|primos|irmaos|casa da|parentes'), ('g_predio', 'do condomínio', r'condomin|predio|edificio|residencial|moradores|bloco|vizinh|villa'),
    ('g_rpg', 'do RPG', r'rpg|d&d|\bdnd\b|dungeon|mesa de|campanha de'), ('g_bola', 'do futebol', r'fut|pelada|racha|bola|volei|society|esport'), ('g_livro', 'da escola', r'escola|turma|facul|curso|aula|tcc|pos |mba|pais do|mestrado'),
    ('g_zen', 'zen', r'yoga|medita|igreja|oracao|consciencia|celula|espirit|terapia|louvor'), ('g_foguete', 'das startups', r'startup|inova|tech|hack|empreend|negocio'),
    ('g_mala', 'do trabalho', r'trabalho|equipe|time |comercial|projeto|vendas|suporte|reuniao|operac|ltda'), ('g_sol', 'da viagem', r'viagem|trip|praia|ferias|retiro|imersao|chacara'), ('g_brinde', 'dos amigos', r'amig|galera|churras|rol[ee]|bar |resenha|bonde|turma do')]

def main():
    A = argparse.ArgumentParser(); A.add_argument('arquivos', nargs='+'); A.add_argument('--eu'); A.add_argument('--ano', type=int); A.add_argument('--mozao'); A.add_argument('--cabelo', default='longo')
    A.add_argument('--nomes', choices=['apelido', 'nome', 'oculto'], default='apelido'); A.add_argument('--nomear', action='append', default=[]); A.add_argument('--grupo', action='append', default=[]); A.add_argument('--foto', action='append', default=[]); A.add_argument('-o', default='dados.json'); a = A.parse_args()
    conv, vistos = [], set()
    for p in a.arquivos:
        try: ms, cr = le(p)
        except Exception as e: print(f'AVISO: pulei {os.path.basename(p)}: {e}'); continue
        ch = (len(ms), ms[0][:2] if ms else 0, ms[-1][:2] if ms else 0)
        if ch in vistos: print(f'AVISO: {os.path.basename(p)} é repetido, pulei'); continue
        vistos.add(ch); conv.append({'nome': nome_conversa(p), 'ms': ms, 'cr': cr, 'au': {m[1] for m in ms}})
    if not conv: sys.exit('ERRO: nenhuma conversa pôde ser lida.')
    todos = collections.Counter(x for c in conv for x in c['au'])
    if a.eu:
        eu = next((x for x in todos if sem(x) == sem(a.eu)), None) or next((x for x in todos if sem(a.eu) in sem(x)), None)
    else:
        t2 = todos.most_common(2); eu = t2[0][0] if len(t2) == 1 or t2[0][1] > t2[1][1] else None
        if not eu and len(conv) == 1 and len(conv[0]['au']) == 2: eu = next((x for x in conv[0]['au'] if sem(x) != sem(conv[0]['nome'])), None)
    if not eu: sys.exit('ERRO: não sei qual é você. Passe --eu com um destes nomes: ' + ', '.join(n for n, _ in todos.most_common(8)))
    ano = a.ano or max(m[0].year for c in conv for m in c['ms'])
    for c in conv: c['grupo'] = c['cr'] or len(c['au']) > 2; c['ms'] = [m for m in c['ms'] if m[0].year == ano]
    conv = [c for c in conv if c['ms']]
    if not conv: sys.exit(f'ERRO: nenhuma mensagem em {ano}.')
    ini = min(m[0] for c in conv for m in c['ms']).date(); fim = max(m[0] for c in conv for m in c['ms']).date(); N = (fim - ini).days + 1
    H, S, D, T = [0] * 24, [0] * 7, [0] * N, collections.Counter(); figr = 0; TR = collections.Counter(); bruto = collections.Counter()
    for c in conv:
        c['env'] = c['rec'] = 0; c['d'] = set()
        for t, au, tx in c['ms']:
            k = tipo(tx); bruto[k] += 1; c['d'].add(t.date())
            if au == eu: c['env'] += 1; H[t.hour] += 1; S[t.weekday()] += 1; D[(t.date() - ini).days] += 1; T[k] += 1
            else: c['rec'] += 1; figr += k == 'figurinhas'; TR[k] += 1
        c['tot'] = c['env'] + c['rec']
    env = sum(c['env'] for c in conv); rec = sum(c['rec'] for c in conv)
    if not env: sys.exit(f'ERRO: "{eu}" não mandou mensagem em {ano}. Confira o --eu.')
    pes = sorted((c for c in conv if not c['grupo']), key=lambda c: -c['tot']); gru = sorted((c for c in conv if c['grupo']), key=lambda c: -c['tot'])
    par = lambda l: {sem(x.split('=', 1)[0]): x.split('=', 1)[1] for x in l if '=' in x}; nm, gm, fm = par(a.nomear), par(a.grupo), par(a.foto)
    if a.mozao:
        i = next((i for i, c in enumerate(pes) if sem(a.mozao) in sem(c['nome'])), None)
        if i is None: print('AVISO: não achei a conversa do mozão entre os arquivos.')
        elif i: print('AVISO: o mozão não é a conversa número 1. O slide 3 fica sem o tema de mozão.')
        moz = i == 0
    else: moz = False
    top = pes[1:5]; rest = top[1:]; ap = {}
    if top: ap[id(top[0])] = ('medalha de prata', 'prata')
    for rot, k, f in [('figurinha carimbada', 'carimbada', lambda c: len(c['d'])), ('rajada', 'rajada', lambda c: c['tot'] / len(c['d'])), ('pingue-pongue', 'pingue', lambda c: -abs(c['env'] / c['tot'] - .5))]:
        if rest: x = max(rest, key=f); ap[id(x)] = (rot, k); rest = [c for c in rest if c is not x]
    P = []
    for i, c in enumerate(pes):
        r = ap.get(id(c), ('', 'prata')); esc = nm.get(sem(c['nome']))
        P.append({'nome': limpa(esc) if esc is not None else (limpa(c['nome']) if a.nomes == 'nome' else ''), 'oculto': a.nomes == 'oculto' and not esc, 'apelido': r[0], 'rosto': r[1], 'env': c['env'], 'rec': c['rec'], 'dias': len(c['d']), 'foto': os.path.abspath(fm[sem(c['nome'])]) if sem(c['nome']) in fm else ''})
    for k in fm:
        if k not in {sem(c['nome']) for c in pes}: print(f'AVISO: --foto "{k}" não bate com nenhuma conversa.')
    G = []
    for c in gru:
        if sem(c['nome']) in gm: rot, _, ic = gm[sem(c['nome'])].partition('|'); ic = ic or 'g_geral'
        else:
            ic, r = next(((i, r) for i, r, x in ICONES if re.search(x, sem(c['nome']))), ('g_geral', 'misterioso')); rot = 'Grupo ' + r
        G.append({'rotulo': limpa(rot), 'icone': ic, 'env': c['env'], 'rec': c['rec'], '_conversa': c['nome']})
    pe, pr = sum(c['env'] for c in pes), sum(c['rec'] for c in pes); ge, gr = sum(c['env'] for c in gru), sum(c['rec'] for c in gru)
    midia_cega = bruto['mídias'] > 0; f = lambda h0, h1: sum(H[h0:h1]) / env; n100 = lambda x: round(100 * x); v1 = lambda x: f'{x:.1f}'.replace('.', ',').replace(',0', '')
    C = []  # (tipo, quanto passou do limite, frase)
    if gr >= 50: C += [('fantasma', gr / max(1, ge) / 15, f'Chegam {round(gr / max(1, ge))} mensagens nos grupos para cada uma que eu mando.'), ('sindico', ge / (ge + gr) / .25, f'De cada 100 mensagens nos meus grupos, {n100(ge / (ge + gr))} são minhas.')]
    if len(pes) >= 3: C.append(('casal', max(c['env'] for c in pes) / env / .5, f'De cada 100 mensagens minhas, {n100(max(c["env"] for c in pes) / env)} vão para a mesma pessoa.'))
    if not midia_cega: C += [('podcaster', T['áudios'] / env / .25, f'De cada 100 mensagens minhas, {n100(T["áudios"] / env)} são áudios. Põe no 2x.'), ('figurinha', T['figurinhas'] / env / .2, f'De cada 100 mensagens minhas, {n100(T["figurinhas"] / env)} são figurinhas.')]
    if pe and pr: C += [('vacuo', pr / pe / 2.5, f'No privado, recebo {v1(pr / pe)} mensagens para cada uma que mando.'), ('monologo', pe / pr / 1.5, f'No privado, mando {v1(pe / pr)} mensagens para cada uma que recebo.')]
    C += [('coruja', f(0, 5) / .25, f'De cada 100 mensagens minhas, {n100(f(0, 5))} saem entre meia-noite e 5h.'), ('galo', f(5, 9) / .25, f'De cada 100 mensagens minhas, {n100(f(5, 9))} saem entre 5h e 9h.')]
    fal = sum(1 for v in D if v)
    if N >= 30: C.append(('sumido', (1 - fal / N) / .6 if fal / N < .4 else 0, f'Só apareci em {fal} de {N} dias.'))
    mp = max((c['env'] for c in pes), default=0) / max(1, pe)
    if len(pes) >= 8 and mp <= .25: C.append(('borboleta', 1 + (len(pes) - 8) / 22, f'Conversei com {len(pes)} pessoas e ninguém dominou a agenda.'))
    ok = [c for c in C if c[1] >= 1]; tp = max(ok, key=lambda c: c[1]) if ok else ('pingue', 1, 'Vai uma, volta uma. Equilíbrio total nas conversas.')
    MES = 'jan fev mar abr mai jun jul ago set out nov dez'.split(); ML = 'janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split()
    r = ini + dt.timedelta(D.index(max(D)))
    dados = {'ano': str(ano), 'periodo': f'{MES[ini.month - 1]} a {MES[fim.month - 1]} de {ano}' if ini.month != fim.month else f'{ML[ini.month - 1]} de {ano}', 'dias_total': N, 'enviadas': env, 'recebidas': rec, 'tipos': dict(T), 'figurinhas_recebidas': figr, 'midias': {k: [T[k], TR[k]] for k in ('imagens', 'figurinhas', 'áudios', 'vídeos', 'arquivos', 'mídias') if T[k] + TR[k]},
        'pessoas': P, 'mozao': moz, 'mozao_cabelo': a.cabelo, 'grupos': G, 'grupos_enviadas': ge, 'grupos_recebidas': gr, 'horas': H, 'semana': S, 'por_dia': D, 'recorde_dia': f'{r.day if r.day > 1 else "1º"} de {ML[r.month - 1]}', 'tipo': tp[0], 'tipo_frase': tp[2], 'tipos_que_bateram': [c[0] for c in sorted(ok, key=lambda c: -c[1])]}
    json.dump(dados, open(a.o, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'Você: {eu}\nPeríodo: {ini:%d/%m/%Y} a {fim:%d/%m/%Y}\nEnviadas {env}, recebidas {rec}\nPessoas: {len(pes)}, grupos: {len(gru)}')
    for c in pes[:5]: print(f'  pessoa: {c["nome"]}: {c["tot"]}')
    for g in G[:5]: print(f'  grupo: {g["_conversa"]}: {g["env"] + g["rec"]} -> {g["rotulo"]} ({g["icone"]})')
    print(f'Tipo: {tp[0]} | {tp[2]}')
    if midia_cega: print('AVISO: a exportação só diz "mídia oculta", então os tipos Podcaster e Figurinha não puderam ser avaliados.')

main()
