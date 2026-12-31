![Your 2026 on WhatsApp, now](cover.png)

# WhatsApp year in review

Turn your WhatsApp chats into illustrated, story-ready images. An AI agent does the work, and you only need your phone.

**English** · [Português](#retrospectiva-do-zap)

## [⬇ Download the skill](https://github.com/artificial-futurist/retrospectiva-do-zap/releases/latest/download/retrospectiva-do-zap.txt)

> The images themselves are in Brazilian Portuguese for now.

![Sample screens made with invented data](exemplos/telas.png)

*Sample made with invented data.*

## How it works

1. **Export** 5 to 10 chats from WhatsApp, including some groups. Open a chat, tap the menu, then *Export chat*, **without media**.
2. **Attach** the exported files and the skill to a conversation with your AI assistant. It needs to accept files and run Python.
3. **Send this:**

   ```
   Use the attached skill to make my WhatsApp year in review. First ask me whether I want photos or nicknames in the top 5, and who my significant other is.
   ```

The images come back in the chat, 1080×1920, ready to post.

## What you get

| Screen | What it shows |
|---|---|
| Opening | days covered, messages sent and received |
| Messages | whether you write, talk or send stickers |
| Files | photos, stickers, voice notes, videos and documents, sent and received |
| Number one | the person who got most of your messages |
| Top 5 | with photos, nicknames, faces only or real names |
| Groups | how many talked, how many you answered, and the noisiest ones |
| Clock and calendar | your peak hour, your record day and the days you vanished |
| Your type | one of 12 characters, from Ghost to Night Owl |

Screens without enough data are skipped.

## Before you start

- Your chats contain other people's messages, and they go to the AI service you choose. Leave out anything sensitive.
- The scripts run wherever your agent runs. They make no network calls and save only counts and chat names, never message text.
- The ranking covers only the chats you attach, not your whole WhatsApp.
- Tell people before you post their name or photo.

## Files

| File | Use it for |
|---|---|
| [`retrospectiva-do-zap.txt`](https://github.com/artificial-futurist/retrospectiva-do-zap/releases/latest/download/retrospectiva-do-zap.txt) | everything in one file, for any AI agent that can run Python |
| [`retrospectiva-do-zap.skill`](https://github.com/artificial-futurist/retrospectiva-do-zap/releases/latest/download/retrospectiva-do-zap.skill) | assistants that support saved skills |
| [`retrospectiva-do-zap/`](retrospectiva-do-zap) | reading or changing the source |

### Run it yourself

```bash
pip install fonttools cairosvg pillow
python retrospectiva-do-zap/scripts/analisar.py chats/*.txt --mozao "Chat name" -o dados.json
python retrospectiva-do-zap/scripts/gerar.py dados.json telas
```

It has been tested with simulated iPhone and Android exports. If yours fails, [open an issue](https://github.com/artificial-futurist/retrospectiva-do-zap/issues) with the error message only, never with your chats.

---

![O seu 2026 no WhatsApp agora](capa.png)

# Retrospectiva do zap

Transforme suas conversas do WhatsApp em telas ilustradas para o Story. Quem faz o trabalho é um agente de IA, e você só precisa do celular.

## [⬇ Baixar a skill](https://github.com/artificial-futurist/retrospectiva-do-zap/releases/latest/download/retrospectiva-do-zap.txt)

## Como fazer

1. **Exporte** de 5 a 10 conversas do WhatsApp, com grupos no meio. Abra a conversa, toque no menu e em *Exportar conversa*, **sem mídia**.
2. **Anexe** os arquivos exportados e a skill numa conversa com a sua IA. Ela precisa aceitar arquivos e rodar Python.
3. **Mande isto:**

   ```
   Use a skill anexada e faça a minha retrospectiva do WhatsApp. Antes, me pergunte se quero fotos ou apelidos no top 5 e quem é meu mozão.
   ```

As imagens voltam no chat, em 1080×1920, prontas para postar.

## O que sai

| Tela | O que mostra |
|---|---|
| Abertura | dias, mensagens enviadas e recebidas |
| Mensagens | se você é de escrever, falar ou mandar figurinha |
| Arquivos | fotos, figurinhas, áudios, vídeos e documentos que foram e vieram |
| Número 1 | a pessoa que mais recebeu mensagens suas |
| Top 5 | com fotos, apelidos, só carinhas ou nomes |
| Grupos | quantos falaram, quantos você respondeu e os mais barulhentos |
| Relógio e calendário | sua hora de pico, seu recorde e os dias em que você sumiu |
| Seu tipo | um de 12 personagens, do Fantasma à Coruja |

As telas sem dados suficientes são puladas.

## Leia antes

- As conversas têm mensagens de outras pessoas e vão para o serviço de IA que você escolher. Deixe de fora o que for delicado.
- Os scripts rodam onde o agente estiver. Não acessam a internet e só guardam contagens e nomes das conversas, nunca o texto das mensagens.
- O ranking vale só para as conversas anexadas, não para o seu WhatsApp inteiro.
- Avise as pessoas antes de postar o nome ou a foto delas.

## Arquivos

| Arquivo | Para que serve |
|---|---|
| [`retrospectiva-do-zap.txt`](https://github.com/artificial-futurist/retrospectiva-do-zap/releases/latest/download/retrospectiva-do-zap.txt) | tudo num arquivo só, para qualquer agente de IA que rode Python |
| [`retrospectiva-do-zap.skill`](https://github.com/artificial-futurist/retrospectiva-do-zap/releases/latest/download/retrospectiva-do-zap.skill) | assistentes que guardam skills |
| [`retrospectiva-do-zap/`](retrospectiva-do-zap) | ler ou mudar o código |

Testado com exportações simuladas de iPhone e Android. Se a sua falhar, [abra uma issue](https://github.com/artificial-futurist/retrospectiva-do-zap/issues) só com a mensagem de erro, nunca com as conversas.

---

[MIT license](LICENSE). The bundled fonts, Dela Gothic One and Familjen Grotesk, use the OFL license. Independent project, not affiliated with WhatsApp, Meta, Instagram or Anthropic.

Co-created with Claude · Cocriado com Claude
