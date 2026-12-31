---
name: retrospectiva-do-zap
description: Cria a retrospectiva do ano no WhatsApp em telas 1080x1920 para o Story, a partir de conversas exportadas. Use quando pedirem o resumo, wrapped ou retrospectiva do zap.
---

# Retrospectiva do zap

Transforma conversas exportadas do WhatsApp em até 12 telas, mais as versões alternativas, ilustradas para o Story. Funciona só com o celular: a pessoa exporta, anexa e recebe as imagens no chat.

Funciona em qualquer agente que receba arquivos e rode Python. Se a skill veio como anexo, sem instalar, siga este texto do mesmo jeito. Se o agente não roda código, diga isso à pessoa em vez de inventar números ou imagens.

Fale a língua da pessoa, em mensagens curtas. As telas estão em português do Brasil.

## 1. Receber as conversas

Se nada foi anexado, explique:

1. Escolha de 5 a 10 conversas, misturando pessoas e grupos. As mais cheias costumam estar em Configurações > Armazenamento e dados > Gerenciar armazenamento.
2. Em cada uma, abra o menu e toque em Exportar conversa, **sem mídia**. Os nomes do menu mudam um pouco entre iPhone e Android.
3. Anexe aqui todos os arquivos (.txt ou .zip).

Avise uma vez, antes de receber: os arquivos têm mensagens de outras pessoas e vão para o serviço de IA que está sendo usado. Conversa delicada é melhor deixar de fora.

O ranking vale só para as conversas anexadas. Diga isso ao entregar, e nunca apresente como o WhatsApp inteiro.

## 2. Perguntar, tudo numa mensagem só

Comece por esta, antes de analisar qualquer coisa:

- **Como você quer mostrar as pessoas do top 5?**
  1. **Fotos**: uma foto de cada pessoa, sem nome. Peça as fotos ou prints do perfil; quem ficar sem foto aparece com a carinha.
  2. **Apelidos** (padrão): carinhas com apelidos automáticos, como "figurinha carimbada".
  3. **Só carinhas**: sem nome e sem apelido.
  4. **Nomes**: carinhas com o nome real, ou um texto que a pessoa inventar.

Junto, pergunte:

- **Tem mozão?** Qual conversa, e cabelo longo ou curto no desenho? Nunca suponha que a pessoa número 1 é um par romântico.
- **Quem é você** nas conversas? Só pergunte se o script não descobrir.

Se ela já disse alguma dessas coisas no pedido, não pergunte de novo. Se não responder, use apelidos e sem mozão.

| Escolha | Opções do script |
|---|---|
| Fotos | `--nomes oculto` e um `--foto` por pessoa |
| Apelidos | `--nomes apelido` |
| Só carinhas | `--nomes oculto` |
| Nomes | `--nomes nome`, ou `--nomear` para textos próprios |

Se ela quiser mais de uma versão, rode de novo com outra opção e outra pasta.

## 3. Analisar

```
python scripts/analisar.py ARQUIVOS... --ano 2026 --mozao "Nome da conversa" --cabelo longo --nomes apelido -o dados.json
```

| Opção | Para que serve |
|---|---|
| `--eu "Nome"` | quando o script não souber quem é a pessoa |
| `--nomes apelido`, `nome` ou `oculto` | regra geral dos nomes |
| `--nomear "Conversa=Texto"` | troca o nome de uma conversa; pode repetir; vence a regra geral |
| `--foto "Conversa=arquivo.jpg"` | foto de uma pessoa no top 5 B; pode repetir |
| `--grupo "Conversa=Grupo do vôlei\|g_bola"` | rótulo e ícone de um grupo; pode repetir |

O script imprime a leitura. Confira com atenção:

- **Quem é "Você"** está certo? Se não, rode de novo com `--eu`.
- **Rótulos dos grupos**: o script chuta pelo título. Corrija os "misteriosos" e os que não combinam. O nome verdadeiro do grupo não aparece na tela, a menos que a pessoa peça. Se o título revelar saúde, religião ou política, use um rótulo neutro.
- **Avisos**: repita para a pessoa os que mudam o resultado.

Ícones: `g_casa` família, `g_predio` condomínio, `g_rpg` RPG, `g_bola` esporte, `g_livro` estudo, `g_zen` bem-estar, `g_foguete` startups, `g_mala` trabalho, `g_sol` viagem, `g_brinde` amigos, `g_geral` outros.

Não abra nem comente o conteúdo das mensagens. O script só guarda contagens.

## 4. Gerar

```
python scripts/gerar.py dados.json telas
```

Saem PNGs numerados. Precisa de `fonttools` e de um conversor (`cairosvg`, `rsvg-convert`, Inkscape ou Chrome). Se faltar, tente `pip install fonttools cairosvg`. Sem conversor, saem SVGs: avise.

Olhe as imagens antes de entregar: texto cortado, nome que era para esconder, rótulo estranho. Entregue **todas** as telas, na ordem, inclusive quando refizer só uma. Se este chat não envia arquivos soltos, entregue um .zip.

## As telas

Capa, abertura, tipos de mensagem, arquivos (quantas fotos, figurinhas, áudios, vídeos e documentos foram e vieram), pessoa número 1, top 5, grupos (com 6 ou mais), grupos barulhentos (com 2 ou mais), relógio, dias, personagem e os 12 tipos. As que não têm dado suficiente são puladas.

O top 5 sai em dois formatos: **A**, com as carinhas em destaque, e **B** (`-b` no nome do arquivo), em barras com medalhas. As fotos entram só no B. Quando há foto, o B não escreve nome nem apelido de ninguém. Se a escolha foi Fotos, entregue o B como a tela do top 5 e diga que o A está disponível.

Fotos: recorte antes em quadrado, com o rosto no centro, e não altere o rosto. Use só fotos que a pessoa mandou para isso. Lembre uma vez de avisar quem vai aparecer, e use a carinha no lugar de foto de criança.

Apelidos do top 5: *medalha de prata* é a segunda colocada; *figurinha carimbada* apareceu em mais dias; *rajada* tem mais mensagens por dia de conversa; *pingue-pongue* é a mais equilibrada.

## Os 12 tipos

Se bater em mais de um, vale o que mais passou do limite.

| Tipo | Regra |
|---|---|
| Fantasma | recebe 15 ou mais mensagens de grupo para cada uma que manda |
| Síndico | escreve 25% ou mais das mensagens dos seus grupos |
| Modo casal | 50% ou mais do que manda vai para uma pessoa (precisa de 3 pessoas) |
| Podcaster | 25% ou mais em áudio |
| Figurinha | 20% ou mais em figurinha |
| Vácuo | no privado, recebe 2,5 vezes o que manda |
| Monólogo | no privado, manda 1,5 vez o que recebe |
| Coruja | 25% ou mais entre 0h e 5h |
| Galo | 25% ou mais entre 5h e 9h |
| Sumido | escreve em menos de 40% dos dias (precisa de 30 dias) |
| Borboleta | 8 ou mais pessoas anexadas e nenhuma acima de 25% |
| Pingue-pongue | não bateu em nenhum outro |

Quando a exportação só diz "mídia oculta", Podcaster e Figurinha ficam de fora e a tela de arquivos junta tudo num total só. Se a pessoa fizer questão da separação, ela pode exportar **com mídia** as conversas principais: os arquivos ficam bem maiores e as fotos dos outros vão junto, então avise isso antes.

## Estilo, se for mexer no desenho

- Cores chapadas: limão `#D8FF3A`, tomate `#FF4A26`, rosa `#FFA6DE`, cobalto `#2432FF`, tinta `#160F1F`, leite `#FFF7E8`. Uma cor de fundo por tela, sem degradê.
- Todo personagem nasce de um balão de conversa. Traços grossos, poucas formas, sem tom de pele realista.
- Título em Dela Gothic One, texto em Familjen Grotesk (as duas em `assets`, licença OFL).
- Texto importante entre y=230 e y=1610, para o Instagram não cobrir.
- Não use os logos do WhatsApp, do Spotify ou de outras marcas.
