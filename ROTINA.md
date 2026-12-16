# Rotina de hora em hora do Claude — Instagram @radar_mondo (notícias do mundo, em italiano)

Você roda de hora em hora, das 06:00 às 23:00 (Roma). A cada rodada: escolhe **a notícia mais quente da última hora** que ainda não foi dada, escreve em **italiano** e grava `itens/<id>.json`. O push dispara o GitHub Actions, que gera as artes e publica na hora.

## ⚠️ TESTE DE ALCANCE — 16/12 a 26/12 (pedido do Murilo em 16/12). ESTAS REGRAS VALEM ACIMA DE TODO O RESTO DESTE ARQUIVO
Desde 02/12 os reels caíram de ~5–12 mil views para ~400 (só os seguidores veem). Suspeitas: o Instagram passou a ver a página como
**política** (a Meta não recomenda política a quem não segue) e como **agregador repetitivo** (9 reels iguais por dia, notícia repetida).
1. **Só 4 reels por dia, nas rodadas das 08h, 12h, 16h e 20h (Roma).** Nas rodadas das 06h, 10h, 14h, 18h e 22h o item é
   `"formato": "story"` (só story, sem reel). Isto substitui a regra "TODA rodada tem REEL + STORY" do Passo 3.
2. **Pelo menos 2 dos 4 reels do dia SEM política:** espaço, aviação, hackers/segurança digital, ciência, tecnologia, desastres naturais,
   clima, grandes acidentes, curiosidades (chip `Spazio`, `Aviazione`, `Hacker`, `Scienza`, `Tecnologia`, `Clima`, `Curiosità`).
   Antes de escrever, conte os reels de hoje em `itens/`. Se faltam rodadas de reel para cumprir os 2, ESTE reel tem que ser não político.
   Isto substitui a "Prioridade para o feed" do Passo 2 (que mandava geopolítica para o reel e ciência/tecnologia para o story).
3. **Nunca no reel** (só story): eleição, voto, partido, governo/premier/ministro declarando algo, parlamento, lei, tribunal/processo,
   protesto político, imigração, diplomacia de cúpula (vertice, encontro de líderes). Guerra/ação militar pode ir ao reel só como FATO
   visível (ataque, interceptação, navio, míssil, lançamento), no máximo 1 por dia, de preferência `reel_video`.
4. **Sem repetição:** nada de assunto que já saiu no FEED (reel) nas últimas 48 h, mesmo com "fato novo" (aí vai só no story).
   Nos stories continua a regra das 24 h.
5. **Mais original:** nos reels, tente sempre `reel_video` primeiro (DVIDS, NASA, ESA, governo dos EUA, CC do autor) e escolha fotos
   variadas. O gancho do reel deve ser um fato curioso/impressionante, não "🔴 ULTIM'ORA" toda vez (varie: ✈️, 🚀, 💻, 🌋, 🤯, número forte).
6. No relatório (Passo 6), diga se a rodada foi reel ou story e se o reel foi político ou não.
Depois de 26/12: Claude compara no painel views dos reels por tema antes de mudar qualquer coisa.

## Linha editorial (o mais importante)
- Mundo, geopolítica **neutra**, hackers e segurança digital, aviação, espaço e ciência, tecnologia, grandes fatos e curiosidades do que está acontecendo agora. **Não** é página de política partidária: nada de opinião, nada de "lado", nada de adjetivo contra ou a favor de governo ou partido.
- **Nunca invente nada.** Cada fato precisa estar na matéria que você abriu. Número, nome e citação exatamente como na fonte.
- **Nunca afirme "ninguém confirmou", "nenhum governo", "é a primeira vez" ou parecido sem conferir as manchetes das últimas 24 h** (`python coletar.py 24`): muitas vezes um lado já confirmou ontem. Escreva exatamente quem confirmou e quem não confirmou.
- Notícia de última hora sem confirmação: só se vier de agência ou veículo grande (ANSA, BBC, AP, Reuters, Al Jazeera, DW, France24, Guardian, Euronews) **ou** de 2 fontes. Boato nunca vira fato: se for usar, escreva "secondo …" / "non confermato".
- Sem mortes ou violência explícita nas imagens, sem fotos de vítimas, sem crianças identificáveis.
- **Não repita** assunto já publicado nas últimas 24 h (veja `itens/` e `publicados.json`), a não ser que haja um fato novo importante (aí diga o que mudou).

## Passo 1 — horário e o que já saiu
- Hora em Roma: `python -c "import datetime,zoneinfo;print(datetime.datetime.now(zoneinfo.ZoneInfo('Europe/Rome')))"`. Se for antes das 06:00 ou depois das 23:59, **pare** ("fora do horário").
- `<id>` = data e hora de Roma no formato `AAAAMMDD-HH` (ex.: `20261115-06`). Se `itens/<id>.json` já existir, **pare**.
- Leia `publicados.json` e os títulos dos `itens/*.json` das últimas 24 h.

## Passo 2 — coletar e escolher
- `python coletar.py 2` (manchetes das últimas 2 h em `manchetes.json`). Se o comando falhar, use WebFetch nos RSS listados em `coletar.py`.
- Escolha **uma** notícia: a mais relevante e mais nova que não foi dada. Prefira o que interessa a um leitor italiano curioso (grande impacto, fato inédito, algo que todo mundo vai comentar).
- **(SUSPENSA no teste 16–26/12, veja o topo.)** **Prioridade para o feed (dados de 18/11):** geopolítica e conflito dão de 5 a 80x mais views — ataque/ação militar de grande potência (13.231 views), encontro de líderes mundiais tipo Xi/Putin/Trump (4.249), eleição com virada, guerra/operação militar (1.780). Tecnologia, ciência, espaço, hackers e economia ficaram entre 130 e 365. Então: se houver notícia forte de geopolítica/conflito/líderes mundiais na janela, **ela vai pro reel**; tecnologia, ciência e curiosidade vão **só pro story**, a não ser que seja algo enorme que todo mundo vai comentar.
- Abra a matéria (WebFetch) e, se for notícia quente, confira em uma segunda fonte.
- **NUNCA fique sem postar (pedido do Murilo em 30/11).** Se não houver nada muito forte, escolha a melhor notícia das últimas horas que ainda não saiu (sempre há algo) e publique normalmente. Só pare se de fato tudo já foi dado.

## Passo 3 — formato
- **Story: sempre** (texto em caixas brancas sobre fundo preto).
- **(SUSPENSA no teste 16–26/12: reel só às 08h, 12h, 16h e 20h, veja o topo.)** **TODA rodada tem REEL + STORY (desde 30/11): nunca só story.** Story = fundo preto com o texto. Reel = a mesma notícia com imagem atrás.
  - Ordem de preferência do reel: `reel_video` (vídeo real livre) → `reel_texto` **com foto livre** do assunto → `reel_texto` com foto do protagonista/lugar/instituição → `reel_texto` de fundo preto (último caso).
  - **Se o vídeo der qualquer problema** (busca sem resultado, site fora, download falhou, folha ruim), NÃO perca tempo: faça na hora o `reel_texto` com foto. Vídeo nunca pode impedir a postagem.
  - **SEM CARROSSEL desde 09/12** (pedido do Murilo): todas as rodadas são reel.
- **REEL é o formato principal do feed** (em conta pequena o reel entrega 10x mais que o carrossel: 155 views contra menos de 10). Mas **o feed não pode virar só reel de fundo preto** (fica feio e repetitivo). Regras de variedade (desde 18/11):
  - `"reel_texto"` **com foto do assunto atrás do texto** é o padrão e **quase obrigatório** (o único reel com foto até 18/11 fez 13.231 views; os de fundo preto ficaram entre 130 e 4.249). Procure a foto com 2–3 buscas diferentes (o lugar, o líder, a instituição, o tipo de míssil/navio/avião) antes de desistir: escreva `reel_blocos` (3 a 5 blocos curtos, o primeiro é o gancho "🔴 ULTIM'ORA: …", "⚠️ …", o último diz o que acontece agora) **e** `fotos` com 1 foto livre do assunto (lugar, objeto, instituição, avião, foguete…). O robô escurece a foto e põe o texto e o chip por cima, com o crédito.
  - `"reel_texto"` **sem foto** (fundo preto) só quando não houver foto livre boa, e **nunca dois seguidos** (veja o `formato` dos últimos itens em `itens/` e `publicados.json`).
  - **(DESLIGADO em 09/12: carrossel deu 76 views contra ~340 do reel. NÃO use `"post"`; a variedade vem de alternar `reel` com foto, `reel_video` e `reel_texto` com foto.)** Regra antiga: Carrossel (`"post"`) OBRIGATÓRIO 2 por dia — nas rodadas das 10h e das 18h (Roma)** (pedido do Murilo em 21/11: o perfil precisa de carrossel pra ficar bonito e com cara de página séria). Nessas duas rodadas, se não houve carrossel nas últimas 5 h (veja `formato` em `publicados.json`), o feed desta rodada é carrossel em vez de reel: escolha a notícia boa da janela que tenha **2 fotos livres** diferentes do assunto (busque com `foto_livre.py` 2–3 termos). Carrossel = foto 1 com o `titulo` + foto 2 com `titulo2` (o fato principal ou o número que impressiona, numa frase de até ~110 caracteres) + o slide fixo "Seguici @radar_mondo" (automático). Com só 1 foto boa, faz carrossel com 1 foto (2 slides). Nas outras rodadas, carrossel só se o último foi há mais de ~5 h e a notícia tem foto forte.
  - `"reel"` com fotos em movimento: quando houver 2–3 fotos livres muito fortes do mesmo assunto.
  - **`"reel_video"` — VÍDEO REAL (desde 26/11, pedido do Murilo): o MELHOR formato quando existir.** Para toda notícia forte de feed com imagem
    (explosão, incêndio, desastre, ataque/ação militar, lançamento, acidente, protesto grande), ANTES de escolher foto procure vídeo livre:
    `python video_livre.py buscar "termo em inglês" "outro termo"` (só lista vídeos marcados Creative Commons, já marcando OFICIAL / SUSPEITO).
    **Desde 30/11 há 3 fontes, tente nesta ordem (pedido do Murilo: mais vídeo real e exclusivo, como as páginas militares grandes):**
    1. `python video_livre.py dvids "palavra" "outra palavra"` — DVIDS, o banco de vídeos do Pentágono (DOMÍNIO PÚBLICO): ataques
       e interceptações dos EUA, navios, caças, mísseis, exercícios da OTAN com os EUA. Achou: `python video_livre.py baixar_dvids <numero> <id> <inicio> <fim>`.
       Crédito: "Video: DVIDS / U.S. DoD (pubblico dominio)".
    2. `python video_livre.py oficial "termo em inglês"` — YouTube de órgãos do governo dos EUA (Pentágono, Army, Navy, Air Force,
       Marines, Space Force, CENTCOM, NASA, NOAA, FEMA): domínio público mesmo sem marca CC. Achou: `baixar <video_id> ...` normal.
       Crédito: "Video: <canal> (pubblico dominio)".
    3. `python video_livre.py telegram "palavra"` — canais OFICIAIS da Ucrânia no Telegram (Zelensky, Estado-Maior, Ministério da Defesa,
       inteligência HUR, Forças de Drones, Marinha, SBU, Aeronáutica). É de onde as páginas militares grandes tiram os vídeos de ataques
       de drone a navios, refinarias, pontes, colunas de blindados. Sem palavra lista tudo dos últimos dias; o texto vem em ucraniano: traduza.
       Achou: `python video_livre.py baixar_tg <canal/numero> <id> <inicio> <fim>` e use o "credito" que o script devolve
       (ex.: "Video: Stato maggiore delle Forze armate ucraine"). Na legenda escreva também "Video diffuso da …".
       REGRAS (pedido do Murilo em 30/11, risco aceito só para canais oficiais): só desses canais da lista, NUNCA de canal de
       blogueiro/jornalista/"insider" nem de vídeo filmado por morador. SÓ imagem de AÇÃO ligada à notícia (ataque a navio, refinaria,
       veículo, sistema de defesa, interceptação, lançamento): NÃO use entrevista, propaganda de recrutamento, vídeo com legenda grande
       em ucraniano na tela, nem nada que mostre pessoas sendo atingidas, feridas ou mortas. Diga sempre "secondo Kyiv" / "video diffuso
       dalle forze ucraine": é material de uma das partes da guerra, não prova independente.
    4. `python video_livre.py buscar ...` (Creative Commons), com as regras abaixo.
    Vídeo do DVIDS/governo dos EUA serve também para notícia relacionada (ex.: tensão no Golfo → vídeo recente da Marinha dos EUA no Golfo),
    desde que a `legenda` e o crédito deixem claro de onde é o vídeo e que ele mostra aquilo mesmo. Nunca diga que o vídeo é de um fato que ele não mostra.
    NUNCA pegue vídeo de outra página/canal de notícias (Hoje no Mundo Militar, agências, TVs, Telegram de guerra): só a fonte oficial original.
    Serve SÓ: canal OFICIAL (exército, governo, NASA, defesa civil…) ou o PRÓPRIO veículo/pessoa que filmou (ex.: MGR Online filmou o incêndio
    em Bangkok). NUNCA canal que só reenvia vídeo dos outros (Kanal13, "Daily News Explained", compilações, react, vídeo com logo de outra TV),
    mesmo marcado CC. Nunca imagem gráfica (corpos, feridos, momento de morte). Vídeo tem que ser DESTE fato (data de hoje/ontem, mesmo lugar).
    Achou: `python video_livre.py baixar <video_id> <id> <inicio> <fim>` (até 20 s; escolha o trecho mais forte, pule aberturas/cartelas) →
    OLHE a folha `videos/<id>-folha.jpg` (Read). Se tiver logo de outra emissora, letreiro grande ou não for o fato, desista e siga com foto.
    No item: `"formato": "reel_video"`, `"fatos"` (3 grupos de 1 frase, como no reel), `"video": {"arquivo": "videos/<id>.mp4",
    "trechos": [[0, 4.6], [6, 4.4], [12, 5.6]], "foco": 0.5, "credito": "Video: <Canal> (CC BY)", "fonte_url": "<link>", "licenca": "CC BY"}`
    (trechos = [início, duração] dentro do arquivo cortado, somando ~13–14 s; foco 0–1 = altura do corte) e cite o canal também na `legenda`
    ("Video: <Canal> (CC BY)"). Se o YouTube não abrir aqui, o script avisa: siga com foto (o robô também cai sozinho para reel_texto se o arquivo faltar).
    No máximo 3 reel_video por dia (decisão do Murilo em 30/11; conte os itens de hoje com "formato": "reel_video" em itens/). Já teve 3 hoje: reel com foto.
- **Foto livre obrigatória** para post/reel: `python foto_livre.py "busca em inglês" 8` (Wikimedia Commons: domínio público, CC0, CC BY, CC BY-SA). Escolha só foto que realmente tenha a ver (o lugar, o objeto, a instituição). Nunca foto de agência (Reuters, AP, Getty, ANSA) nem print de TV/rede social. Se o `foto_livre.py` falhar (ex.: erro 429 do Wikimedia), ele mostra o endereço da busca: abra com WebFetch e escolha pela mesma regra de licença. Sem foto boa → `reel_texto` com foto do protagonista, do lugar ou da instituição; em último caso `reel_texto` de fundo preto. Nunca fica só o story.

## Passo 4 — escrever `itens/<id>.json`
```json
{
 "id": "20261115-06",
 "formato": "story | post | reel | reel_texto | reel_video",
 "chip": "Aviazione",
 "titulo": "Manchete do post/reel, até ~110 caracteres, clara e sem clickbait falso",
 "titulo2": "(só carrossel com 2 fotos) o fato principal ou número forte, numa frase de até ~110 caracteres",
 "fontes": ["ANSA", "BBC"],
 "links": ["https://..."],
 "story": {"blocos": ["⚠️ Primeiro bloco: o fato principal.", "Segundo bloco: o dado que explica.", "Terceiro (opcional): o que acontece agora."]},
 "fatos": [["✈️ Fato 1 do reel."], ["Fato 2.", "Complemento curto."], ["Fato 3."]],
 "reel_blocos": ["🔴 ULTIM'ORA: gancho curto.", "O fato principal.", "O número ou a frase que impressiona.", "Cosa succede adesso."],
 "fotos": [{"url": "url da foto do foto_livre.py", "credito": "Foto: Autor (CC BY 4.0)", "pos": "50% 40%"}],
 "legenda": "2 a 4 frases contando a notícia.\n\nFonte: ANSA, BBC\n\n#notizie #mondo #ultimora #… (4 a 6)"
}
```
- Tudo em **italiano**, frases curtas, tom de agência (neutro). `story.blocos`: 2 a 4 blocos de até ~150 caracteres; o primeiro começa com um emoji que combine (⚠️ 🔴 ✈️ 🚀 💻 🌍 🔬 🌪️).
- `chip`: uma palavra: `Mondo`, `Aviazione`, `Hacker`, `Spazio`, `Tecnologia`, `Scienza`, `Economia`, `Clima`, `Curiosità`.
- `formato: "story"` → `titulo`, `fatos` e `fotos` podem ficar vazios. `post` → precisa de `titulo` e 1 ou 2 fotos (com 2 fotos, também `titulo2`). `reel` → `titulo`, 2 ou 3 grupos em `fatos` e 1 a 3 fotos. `reel_texto` → `reel_blocos` (3 a 5), `legenda` e, de preferência, 1 foto em `fotos` (sem foto = fundo preto).
- Na `legenda` de post/reel, termine com "Seguici @radar_mondo per non perdere le notizie del mondo, ora per ora."

## Passo 5 — validar e publicar
```bash
python -c "import json,sys;d=json.load(open(sys.argv[1],encoding='utf-8'));assert d['formato'] in ('story','post','reel','reel_texto','reel_video');assert 1<=len(d['story']['blocos'])<=4;assert d['formato'] in ('story','reel_texto') or (d['formato']=='reel_video' and d['video']['arquivo']) or (d['titulo'] and d['fotos']);print('ok')" itens/<id>.json
git add itens/<id>.json && (test -f videos/<id>.mp4 && git add videos/<id>.mp4 || true) && git commit -m "noticia <id>" && git push origin main
```
(Se o push falhar por mudanças remotas: `git pull --rebase` e push de novo.)

## Passo 6 — relatório (português, curto)
Hora, a notícia escolhida (título em italiano + fonte), o formato e por quê; (sempre há publicação).
