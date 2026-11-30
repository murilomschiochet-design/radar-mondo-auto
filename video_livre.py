"""Vídeo REAL e LIVRE para o reel do @radar_mondo (YouTube com licença Creative Commons BY ou canal oficial de governo).

  python video_livre.py buscar "termo em inglês" ["outro termo" ...]
      -> lista só vídeos marcados Creative Commons, com canal, duração, data e se o canal é OFICIAL ou SUSPEITO (reenvio).
  python video_livre.py oficial "termo em inglês" ["outro termo" ...]
      -> busca no YouTube SEM filtro de licença e mostra só canais do GOVERNO DOS EUA (Pentágono, Army, Navy, Air Force,
         Marines, Space Force, CENTCOM, NASA, NOAA...): obra do governo federal americano é DOMÍNIO PÚBLICO.
  python video_livre.py dvids "termo" ["outro termo" ...]
      -> procura nos vídeos recentes do DVIDS (agência de imagens do Pentágono, domínio público).
  python video_livre.py baixar_dvids <numero_do_video_dvids> <iid> [inicio fim]
      -> baixa o vídeo do DVIDS e corta igual ao "baixar".
  python video_livre.py telegram ["palavra" ...]
      -> vídeos dos últimos dias nos canais OFICIAIS da Ucrânia no Telegram (Zelensky, Estado-Maior, Ministério da Defesa,
         inteligência militar HUR, Forças de Drones, Marinha, SBU). Sem palavra = lista todos. Texto em ucraniano: traduza.
  python video_livre.py baixar_tg <canal/numero> <iid> [inicio fim]
      -> baixa o vídeo daquele post e corta igual ao "baixar". Crédito obrigatório (vem pronto no resultado).
  python video_livre.py baixar <video_id> <iid> [inicio fim]
      -> confere a licença de novo, baixa até 720p, corta [inicio, fim] (máx. 20 s, sem som) em videos/<iid>.mp4
         e gera videos/<iid>-folha.jpg (1 quadro a cada 2 s) para você OLHAR antes de usar.

Regras (ver ROTINA.md): só quem FILMOU (o próprio veículo/pessoa) ou canal OFICIAL (exército, governo, agência espacial, defesa civil).
Canal que só reenvia vídeo dos outros (Kanal13, "Daily News Explained", compilações, react) NÃO serve, mesmo marcado CC.
Nada gráfico (corpos, feridos, momento de morte). Sem acesso ao YouTube aqui -> o script avisa e o reel segue com foto.
"""
import json
import os
import subprocess
import sys
import urllib.parse

try:
    import truststore
    truststore.inject_into_ssl()
except ImportError:
    pass
for _ca in ("/root/.ccr/ca-bundle.crt", os.environ.get("SSL_CERT_FILE", "")):
    if _ca and os.path.exists(_ca):
        os.environ.setdefault("SSL_CERT_FILE", _ca)
        os.environ.setdefault("REQUESTS_CA_BUNDLE", _ca)
        break
try:
    import yt_dlp
except ImportError:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "yt-dlp"], check=False)
    import yt_dlp

BASE = os.path.dirname(os.path.abspath(__file__))
OFICIAIS = ("the u.s. army", "u.s. army", "u.s. navy", "u.s. air force", "u.s. marine corps", "u.s. department of defense",
            "department of war", "dvids", "u.s. central command", "nasa", "esa", "nato", "the white house", "un video", "united nations",
            "protezione civile", "vigili del fuoco", "polizia di stato", "carabinieri", "guardia costiera", "esercito italiano",
            "ministry of defence of ukraine", "ministry of defense of ukraine", "general staff of the armed forces of ukraine",
            "israel defense forces", "idf", "european commission", "european parliament", "noaa", "usgs", "fema", "jaxa", "spacex")
# governo federal dos EUA = domínio público (17 U.S.C. § 105). Só canais oficiais desses órgãos.
DOMINIO_PUBLICO = ("u.s. department of defense", "department of war", "dod news", "the u.s. army", "u.s. army", "u.s. navy",
                   "u.s. air force", "u.s. marine corps", "u.s. space force", "united states space force", "dvids",
                   "u.s. central command", "u.s. european command", "u.s. indo-pacific command", "u.s. africa command",
                   "u.s. southern command", "u.s. northern command", "u.s. pacific fleet", "u.s. coast guard", "nasa",
                   "noaa", "usgs", "fema", "the white house", "u.s. department of state")
SUSPEITOS = ("kanal13", "daily news explained", "the matrix is glitching", "opinion_reports", "new informative", "masked woman",
             "useful advice", "global trending", "youth pilot", "world war", "react", "compilation", "breaking news 24", "news hub")


def tipo_canal(canal):
    c = (canal or "").lower()
    if any(s in c for s in SUSPEITOS):
        return "SUSPEITO (reenvio — não usar)"
    if any(o == c or o in c for o in OFICIAIS):
        return "OFICIAL"
    return "verificar: é quem filmou?"


def buscar(termos):
    for q in termos:
        print(f"\n### {q}")
        url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(q) + "&sp=EgIwAQ%253D%253D"   # filtro Creative Commons
        try:
            with yt_dlp.YoutubeDL({"extract_flat": True, "quiet": True, "no_warnings": True, "playlistend": 15}) as y:
                ents = (y.extract_info(url, download=False).get("entries") or [])[:15]
        except Exception as e:
            print("SEM ACESSO AO YOUTUBE AQUI:", str(e)[:160], "-> siga com foto.")
            return
        for e in ents:
            print(f"{e.get('id')} | {e.get('channel')} | {e.get('duration')} s | {tipo_canal(e.get('channel'))} | {e.get('title')}")


def dominio_publico(canal):
    c = (canal or "").lower().strip()
    return any(o == c or c.startswith(o) for o in DOMINIO_PUBLICO)


def oficial(termos):
    for q in termos:
        print(f"\n### {q} (só governo dos EUA, domínio público)")
        url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(q)
        try:
            with yt_dlp.YoutubeDL({"extract_flat": True, "quiet": True, "no_warnings": True, "playlistend": 40}) as y:
                ents = (y.extract_info(url, download=False).get("entries") or [])[:40]
        except Exception as e:
            print("SEM ACESSO AO YOUTUBE AQUI:", str(e)[:160], "-> tente dvids ou siga com foto.")
            return
        achou = 0
        for e in ents:
            if dominio_publico(e.get("channel")):
                achou += 1
                print(f"{e.get('id')} | {e.get('channel')} | {e.get('duration')} s | DOMÍNIO PÚBLICO | {e.get('title')}")
        if not achou:
            print("nenhum vídeo de canal do governo americano para esse termo")


def _get(url):
    import urllib.request
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (RadarMondo free-video lookup)"})
    return urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")


def dvids(termos):
    import re
    import html as H
    itens = {}
    for feed in ("https://www.dvidshub.net/rss/video", "https://www.dvidshub.net/rss/search?filter%5Btype%5D=video"):
        try:
            x = _get(feed)
        except Exception as e:
            print("SEM ACESSO AO DVIDS:", str(e)[:120])
            continue
        for it in x.split("<item>")[1:]:
            link = re.search(r"<link>(.*?)</link>", it, re.S)
            m = link and re.search(r"/video/(\d+)/", link.group(1))
            if not m:
                continue
            tt = re.search(r"<title>(.*?)</title>", it, re.S)
            dd = re.search(r"<description>(.*?)</description>", it, re.S)
            pd = re.search(r"<pubDate>(.*?)</pubDate>", it)
            tit = H.unescape(re.sub(r"<!\[CDATA\[|\]\]>", "", tt.group(1) if tt else "")).strip()
            desc = H.unescape(re.sub(r"<[^>]+>", " ", dd.group(1) if dd else ""))
            itens[m.group(1)] = (tit, desc, pd.group(1) if pd else "")
    print(f"{len(itens)} vídeos recentes no DVIDS")
    for q in termos:
        palavras = [p for p in q.lower().split() if len(p) > 2]
        print(f"\n### {q}")
        hits = [(i, t, d) for i, (t, ds, d) in itens.items() if all(p in (t + " " + ds).lower() for p in palavras)]
        for i, t, d in hits[:15]:
            print(f"{i} | {d[:16]} | {t}")
        if not hits:
            print("nada com essas palavras nos vídeos recentes")


def baixar_dvids(num, iid, ini=None, fim=None):
    import re
    import urllib.request
    pag = f"https://www.dvidshub.net/video/{num}"
    try:
        h = _get(pag)
    except Exception as e:
        sys.exit(f"SEM ACESSO AO DVIDS: {str(e)[:120]} -> siga com foto.")
    mp4s = re.findall(r"https?://[^\"'\s<>]+\.mp4", h)
    if not mp4s:
        sys.exit("RECUSADO: não achei o arquivo .mp4 nessa página do DVIDS.")
    tt = re.search(r"<title>(.*?)</title>", h, re.S)
    os.makedirs(os.path.join(BASE, "videos"), exist_ok=True)
    bruto = os.path.join(BASE, "videos", f"_{iid}.mp4")
    req = urllib.request.Request(mp4s[0], headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120) as r, open(bruto, "wb") as out:
        out.write(r.read())
    _cortar(bruto, iid, ini, fim, None, {"canal": "DVIDS (U.S. Department of Defense)",
                                          "licenca": "Domínio público (governo dos EUA)", "fonte_url": pag,
                                          "titulo": tt.group(1).strip() if tt else "",
                                          "credito": "Video: DVIDS / U.S. DoD (pubblico dominio)"})


# canais OFICIAIS do governo/forças armadas da Ucrânia no Telegram (vídeo divulgado para a imprensa; uso com crédito)
TELEGRAM_UA = {
    "V_Zelenskiy_official": "Presidenza ucraina (Zelensky)",
    "GeneralStaffZSU": "Stato maggiore delle Forze armate ucraine",
    "ministry_of_defense_ua": "Ministero della Difesa ucraino",
    "DIUkraine": "Intelligence militare ucraina (HUR)",
    "usf_army": "Forze dei sistemi senza pilota ucraine",
    "ukrainian_navy": "Marina militare ucraina",
    "SBUkr": "Servizio di sicurezza ucraino (SBU)",
    "kpszsu": "Aeronautica militare ucraina",
}


def _tg_posts(canal, paginas=3):
    import re
    import html as H
    posts, antes = [], None
    for _ in range(paginas):
        url = f"https://t.me/s/{canal}" + (f"?before={antes}" if antes else "")
        try:
            h = _get(url)
        except Exception as e:
            print(f"SEM ACESSO AO TELEGRAM ({canal}): {str(e)[:100]}")
            break
        blocos = h.split('<div class="tgme_widget_message_wrap')[1:]
        if not blocos:
            break
        for b in blocos:
            dp = re.search(r'data-post="([^"]+)"', b)
            if not dp:
                continue
            num = int(dp.group(1).split("/")[-1])
            antes = num if antes is None or num < antes else antes
            vids = re.findall(r'<video[^>]+src="([^"]+)"', b)
            if not vids:
                continue
            quando = (re.search(r'datetime="([^"]+)"', b) or [None, ""])[1]
            txt = re.search(r'tgme_widget_message_text[^>]*>(.*?)</div>', b, re.S)
            txt = re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", txt.group(1) if txt else ""))).strip()
            posts.append({"post": dp.group(1), "quando": quando, "texto": txt, "video": H.unescape(vids[0])})
    return posts


def telegram(termos):
    palavras = [p.lower() for t in termos for p in t.split() if len(p) > 2]
    for canal, nome in TELEGRAM_UA.items():
        ps = _tg_posts(canal)
        if palavras:
            ps = [p for p in ps if any(w in p["texto"].lower() for w in palavras)]
        print(f"\n### {nome} (t.me/{canal}) — {len(ps)} vídeo(s)")
        for p in sorted(ps, key=lambda x: x["quando"], reverse=True)[:8]:
            print(f"{p['post']} | {p['quando'][:16]} | {p['texto'][:220]}")


def baixar_tg(post, iid, ini=None, fim=None):
    import urllib.request
    canal, num = post.split("/")[-2], int(post.split("/")[-1])
    if canal not in TELEGRAM_UA:
        sys.exit(f"RECUSADO: {canal} não é um canal oficial da lista.")
    ps = [p for p in _tg_posts(canal, 1) if p["post"] == f"{canal}/{num}"]
    if not ps:   # post mais antigo: olha mais páginas
        ps = [p for p in _tg_posts(canal, 6) if p["post"] == f"{canal}/{num}"]
    if not ps:
        sys.exit("RECUSADO: não achei vídeo nesse post (pode ser grande demais para a versão web do Telegram).")
    os.makedirs(os.path.join(BASE, "videos"), exist_ok=True)
    bruto = os.path.join(BASE, "videos", f"_{iid}.mp4")
    req = urllib.request.Request(ps[0]["video"], headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120) as r, open(bruto, "wb") as out:
        out.write(r.read())
    _cortar(bruto, iid, ini, fim, None, {"canal": f"{TELEGRAM_UA[canal]} (Telegram ufficiale)",
                                          "licenca": "vídeo oficial divulgado pelo governo ucraniano (uso de crônica, com crédito)",
                                          "fonte_url": f"https://t.me/{canal}/{num}", "titulo": ps[0]["texto"][:160],
                                          "credito": f"Video: {TELEGRAM_UA[canal]}"})


def baixar(vid, iid, ini=None, fim=None):
    url = f"https://www.youtube.com/watch?v={vid}"
    os.makedirs(os.path.join(BASE, "videos"), exist_ok=True)
    tmp = os.path.join(BASE, "videos", f"_{iid}.%(ext)s")
    opts = {"quiet": True, "no_warnings": True, "noprogress": True, "outtmpl": tmp, "merge_output_format": "mp4",
            "format": "bv*[height<=720][ext=mp4]/bv*[height<=720]/b[height<=720]"}
    try:
        with yt_dlp.YoutubeDL(opts) as y:
            info = y.extract_info(url, download=False)
            lic = info.get("license") or ""
            if "creative commons" not in lic.lower() and tipo_canal(info.get("channel")) != "OFICIAL" and not dominio_publico(info.get("channel")):
                sys.exit(f"RECUSADO: licença '{lic or 'padrão do YouTube'}' e canal não oficial ({info.get('channel')}).")
            if tipo_canal(info.get("channel")).startswith("SUSPEITO"):
                sys.exit(f"RECUSADO: canal de reenvio ({info.get('channel')}).")
            info = y.extract_info(url, download=True)
            bruto = y.prepare_filename(info)
    except SystemExit:
        raise
    except Exception as e:
        sys.exit(f"SEM ACESSO AO YOUTUBE AQUI: {str(e)[:160]} -> siga com foto.")
    if not os.path.exists(bruto):
        bruto = os.path.splitext(bruto)[0] + ".mp4"
    lic = info.get("license") or ("domínio público (governo dos EUA)" if dominio_publico(info.get("channel")) else "oficial")
    _cortar(bruto, iid, ini, fim, info.get("duration"), {"canal": info.get("channel"), "licenca": lic, "fonte_url": url,
                                                           "titulo": info.get("title")})


def _cortar(bruto, iid, ini, fim, duracao, meta):
    ini = float(ini or 0)
    fim = float(fim) if fim else min(float(duracao or 20), ini + 20)
    fim = min(fim, ini + 20)
    saida = os.path.join(BASE, "videos", f"{iid}.mp4")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(ini), "-to", str(fim), "-i", bruto, "-an",
                    "-vf", "scale='min(1080,iw)':-2", "-c:v", "libx264", "-crf", "24", "-preset", "veryfast", saida], check=True)
    os.remove(bruto)
    folha = os.path.join(BASE, "videos", f"{iid}-folha.jpg")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", saida, "-vf", "fps=1/2,scale=240:-2,tile=5x2", "-frames:v", "1", folha])
    print(json.dumps(dict({"arquivo": f"videos/{iid}.mp4", "duracao": round(fim - ini, 1)}, **meta,
                          folha=f"videos/{iid}-folha.jpg (OLHE e depois NÃO faça commit dela)",
                          tamanho_mb=round(os.path.getsize(saida) / 1e6, 1)), ensure_ascii=False, indent=1))

if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "buscar":
        buscar(sys.argv[2:])
    elif len(sys.argv) >= 3 and sys.argv[1] == "oficial":
        oficial(sys.argv[2:])
    elif len(sys.argv) >= 3 and sys.argv[1] == "dvids":
        dvids(sys.argv[2:])
    elif len(sys.argv) >= 4 and sys.argv[1] == "baixar_dvids":
        baixar_dvids(*sys.argv[2:6])
    elif len(sys.argv) >= 2 and sys.argv[1] == "telegram":
        telegram(sys.argv[2:])
    elif len(sys.argv) >= 4 and sys.argv[1] == "baixar_tg":
        baixar_tg(*sys.argv[2:6])
    elif len(sys.argv) >= 4 and sys.argv[1] == "baixar":
        baixar(*sys.argv[2:6])
    else:
        print(__doc__)
