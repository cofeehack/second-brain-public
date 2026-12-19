#!/usr/bin/env python3
"""Extrae los enlaces de video (Bunny Stream) de un curso de buscadoresflamencos.com.

Uso normal (con tu sesion):
    python3 garrapatera.py --cookie-file cookies.txt --out enlaces.md

Solo convertir embeds que ya tienes:
    python3 garrapatera.py --embed <url_embed> [<url_embed> ...]

Otros: --lesson URL  (probar una leccion concreta), --list (ver temario), --quality 720p
"""
import argparse, gzip, json, re, sys, time
import urllib.request, urllib.error

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")
SITE = "https://buscadoresflamencos.com/"
CURRICULUM = json.loads(r"""[["CLASE DEMOSTRACIÓN", "Rumbera pero latina", "https://buscadoresflamencos.com/lecciones/rumbera-pero-latina/"], ["Bienvenida", "Bienvenidos al Conservatorio Garrapatero", "https://buscadoresflamencos.com/lecciones/bienvenidos-al-conservatorio-garrapatero/"], ["El origen de \"Los Delincuentes\"", "¿Quién son los “Delinqüentes”?", "https://buscadoresflamencos.com/lecciones/quien-son-los-delincuentes/"], ["El origen de \"Los Delincuentes\"", "Las referencias de la guitarra garrapatera", "https://buscadoresflamencos.com/lecciones/las-referencias-de-la-guitarra-garrapatera/"], ["El origen de \"Los Delincuentes\"", "Los discos que han marcado la música de “Los Delinqüentes”", "https://buscadoresflamencos.com/lecciones/los-discos-que-han-marcado-la-musica-de-los-delincuentes/"], ["El origen de \"Los Delincuentes\"", "Las 3 patas del conservatorio garrapatero.mp4", "https://buscadoresflamencos.com/lecciones/las-3-patas-del-conservatorio-garrapatero-mp4/"], ["01. El Ritmo", "Patrones de Rumba", "https://buscadoresflamencos.com/lecciones/patrones-de-rumba/"], ["01. El Ritmo", "1er patrón de rumba: el que más usamos", "https://buscadoresflamencos.com/temas/1er-patron-de-rumba-el-que-mas-usamos/"], ["01. El Ritmo", "Acentos sobre el ritmo básico", "https://buscadoresflamencos.com/temas/acentos-sobre-el-ritmo-basico/"], ["01. El Ritmo", "2º patrón de rumba", "https://buscadoresflamencos.com/temas/2o-patron-de-rumba/"], ["01. El Ritmo", "Detalles a recalcar del 2º patrón", "https://buscadoresflamencos.com/temas/detalles-a-recalcar-del-2o-patron/"], ["01. El Ritmo", "3er patrón de rumba", "https://buscadoresflamencos.com/temas/3er-patron-de-rumba/"], ["01. El Ritmo", "Variante del 3er patrón", "https://buscadoresflamencos.com/temas/variante-del-3er-patron/"], ["01. El Ritmo", "4to patrón de rumba: con púa", "https://buscadoresflamencos.com/temas/4to-patron-de-rumba-con-pua/"], ["01. El Ritmo", "Remates de Rumba", "https://buscadoresflamencos.com/lecciones/remates-de-rumba/"], ["01. El Ritmo", "Remate básico de rumba", "https://buscadoresflamencos.com/temas/remate-basico-de-rumba/"], ["01. El Ritmo", "Variante del remate básico", "https://buscadoresflamencos.com/temas/variante-del-remate-basico/"], ["01. El Ritmo", "Variante tirando de muñeca", "https://buscadoresflamencos.com/temas/variante-tirando-de-muneca/"], ["01. El Ritmo", "Los molinillos", "https://buscadoresflamencos.com/temas/los-molinillos/"], ["01. El Ritmo", "Molinillo de subida", "https://buscadoresflamencos.com/temas/molinillo-de-subida/"], ["01. El Ritmo", "Otros ritmos que usamos", "https://buscadoresflamencos.com/lecciones/otros-ritmos-que-usamos/"], ["01. El Ritmo", "Cosas blueseras que están en el rock", "https://buscadoresflamencos.com/temas/cosas-blueseras-que-estan-en-el-rock/"], ["01. El Ritmo", "Ritmos más funkylones", "https://buscadoresflamencos.com/temas/ritmos-mas-funkylones/"], ["01. El Ritmo", "El rollo Bob Marley", "https://buscadoresflamencos.com/temas/el-rollo-bob-marley/"], ["01. El Ritmo", "El argpegio de los Beatles que meto hasta la saciedad", "https://buscadoresflamencos.com/temas/el-argpegio-de-los-beatles-que-meto-hasta-la-saciedad/"], ["02. La Armonía y 03. la Melodía", "Cómo transformo los acordes", "https://buscadoresflamencos.com/lecciones/como-transformo-los-acordes/"], ["02. La Armonía y 03. la Melodía", "Convertir acordes normales en acordes blues", "https://buscadoresflamencos.com/temas/convertir-acordes-normales-en-acordes-blues/"], ["02. La Armonía y 03. la Melodía", "Aplicado a un tema: “Fumata de ladrillo”", "https://buscadoresflamencos.com/temas/aplicado-a-un-tema-fumata-de-ladrillo/"], ["02. La Armonía y 03. la Melodía", "La influencia de los Beatles en nuestra música", "https://buscadoresflamencos.com/temas/la-influencia-de-los-beatles-en-nuestra-musica/"], ["02. La Armonía y 03. la Melodía", "Nuestra parte más “Venenosa” (Pata Negra , Kiko Veneno . . .)", "https://buscadoresflamencos.com/temas/nuestra-parte-mas-venenosa-pata-negra-kiko-veneno/"], ["02. La Armonía y 03. la Melodía", "Cómo uso las escalas", "https://buscadoresflamencos.com/lecciones/como-uso-las-escalas/"], ["02. La Armonía y 03. la Melodía", "Las escalas que más uso para jugar con la guitarra", "https://buscadoresflamencos.com/temas/las-escalas-que-mas-uso-para-jugar-con-la-guitarra/"], ["02. La Armonía y 03. la Melodía", "Ejemplo de uso en mis solos", "https://buscadoresflamencos.com/temas/ejemplo-de-uso-en-mis-solos/"], ["02. La Armonía y 03. la Melodía", "Mis mejores riffs y sus influencias", "https://buscadoresflamencos.com/lecciones/mis-mejores-riffs-y-sus-influencias/"], ["02. La Armonía y 03. la Melodía", "Los guitarristas que más me han marcado", "https://buscadoresflamencos.com/temas/los-guitarristas-que-mas-me-han-marcado/"], ["02. La Armonía y 03. la Melodía", "Jimi Hendrix en la intro de “Esos bichos que nacen de los claveles”", "https://buscadoresflamencos.com/temas/jimi-hendrix-en-la-intro-de-esos-bichos-que-nacen-de-los-claveles/"], ["02. La Armonía y 03. la Melodía", "La intro rockera de “Gato callejero”", "https://buscadoresflamencos.com/temas/la-intro-rockera-de-gato-callejero/"], ["02. La Armonía y 03. la Melodía", "El riff punky de “Fumata de ladrillo”", "https://buscadoresflamencos.com/temas/el-riff-punky-de-fumata-de-ladrillo/"], ["Las 3 Canciones de más emblemáticas de \"Los Delincuentes\"", "A la luz del lorenzo", "https://buscadoresflamencos.com/lecciones/a-la-luz-del-lorenzo/"], ["Las 3 Canciones de más emblemáticas de \"Los Delincuentes\"", "Por partes con acordes sencillos", "https://buscadoresflamencos.com/temas/por-partes-con-acordes-sencillos-3/"], ["Las 3 Canciones de más emblemáticas de \"Los Delincuentes\"", "Con acordes oficiales", "https://buscadoresflamencos.com/temas/con-acordes-oficiales/"], ["Las 3 Canciones de más emblemáticas de \"Los Delincuentes\"", "La segunda guitarra", "https://buscadoresflamencos.com/temas/la-segunda-guitarra-3/"], ["Las 3 Canciones de más emblemáticas de \"Los Delincuentes\"", "Punteo y solo de guitarra", "https://buscadoresflamencos.com/temas/punteo-y-solo-de-guitarra-3/"], ["Las 3 Canciones de más emblemáticas de \"Los Delincuentes\"", "El aire de la calle", "https://buscadoresflamencos.com/lecciones/el-aire-de-la-calle/"], ["Las 3 Canciones de más emblemáticas de \"Los Delincuentes\"", "Vamos por partes", "https://buscadoresflamencos.com/temas/vamos-por-partes/"], ["Las 3 Canciones de más emblemáticas de \"Los Delincuentes\"", "La intro", "https://buscadoresflamencos.com/temas/la-intro/"], ["Las 3 Canciones de más emblemáticas de \"Los Delincuentes\"", "El punteíto del medio", "https://buscadoresflamencos.com/temas/el-punteito-del-medio/"], ["Las 3 Canciones de más emblemáticas de \"Los Delincuentes\"", "La primavera trompetera", "https://buscadoresflamencos.com/lecciones/la-primavera-trompetera/"], ["Las 3 Canciones de más emblemáticas de \"Los Delincuentes\"", "Todo el tema por partes", "https://buscadoresflamencos.com/temas/todo-el-tema-por-partes/"], ["Despedida", "Enhorabuena por llegar hasta aquí", "https://buscadoresflamencos.com/lecciones/enhorabuena-por-llegar-hasta-aqui-2/"], ["Directos", "01. Mayo 2026", "https://buscadoresflamencos.com/lecciones/01-mayo-2026-2/"]]""")


def http(url, cookie=None, referer=None, timeout=40, head=False):
    req = urllib.request.Request(url, method="HEAD" if head else "GET")
    for k, v in (("User-Agent", UA), ("Accept", "*/*"),
                 ("Accept-Language", "es-ES,es;q=0.9")):
        req.add_header(k, v)
    if referer:
        req.add_header("Referer", referer)
    if cookie:
        req.add_header("Cookie", cookie)
    try:
        r = urllib.request.urlopen(req, timeout=timeout)
        body = b"" if head else r.read()
        if body and r.headers.get("Content-Encoding") == "gzip":
            body = gzip.decompress(body)
        return r.geturl(), r.status, r.headers, body.decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return url, e.code, e.headers, ""
    except Exception:
        return url, 0, {}, ""


def load_cookie(path):
    txt = open(path, encoding="utf-8", errors="replace").read()
    if txt.lower().startswith("cookie:"):
        return txt.split(":", 1)[1].strip()
    pairs = []
    for line in txt.splitlines():                      # formato Netscape
        if not line.strip() or line.startswith("#"):
            continue
        f = line.split("\t")
        if len(f) >= 7 and "buscadoresflamencos" in f[0]:
            pairs.append(f[5] + "=" + f[6])
    return "; ".join(dict.fromkeys(pairs)) if pairs else txt.strip()


def resolve_embed(embed_url):
    _, code, _, page = http(embed_url)
    if code != 200:
        return None
    m = re.search(r"https://vz-[a-z0-9-]+\.b-cdn\.net/[a-z0-9-]+", page)
    if not m:
        return None
    cdn = m.group(0)
    quals = []
    for q in ("1080p", "720p", "480p", "360p", "240p"):
        u = "%s/play_%s.mp4" % (cdn, q)
        _, c, h, _ = http(u, referer=SITE, head=True, timeout=20)
        if c == 200:
            n = int(h.get("Content-Length") or 0)
            quals.append((q, u, n))
    return {"embed": embed_url, "hls": cdn + "/playlist.m3u8", "qualities": quals}


def lesson_embed(url, cookie):
    final, code, _, body = http(url, cookie=cookie)
    if code != 200 or "/cursos/" in final:
        return None, code
    m = re.search(r"iframe\.mediadelivery\.net/embed/(\d+)/([A-Za-z0-9-]+)", body)
    if not m:
        return None, code
    return "https://iframe.mediadelivery.net/embed/%s/%s" % (m.group(1), m.group(2)), code


def fmt_mb(n):
    return "%d MB" % round(n / 1048576) if n else "?"


def render(items):
    out, section = [], None
    for sec, title, url, emb in items:
        if sec != section:
            section = sec
            out.append("\n## %s\n" % sec)
        out.append("- **%s**" % title)
        out.append("  - leccion: %s" % url)
        if not emb:
            out.append("  - sin embed (revisa la sesion o el acceso)")
            continue
        r = resolve_embed(emb["embed"]) if isinstance(emb, dict) else resolve_embed(emb)
        if not r:
            out.append("  - embed sin resolver: %s" % (emb["embed"] if isinstance(emb, dict) else emb))
            continue
        out.append("  - embed: %s" % r["embed"])
        for q, u, n in r["qualities"]:
            out.append("  - %s (%s): %s" % (q, fmt_mb(n), u))
        out.append("  - HLS: %s" % r["hls"])
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cookie")
    ap.add_argument("--cookie-file")
    ap.add_argument("--embed", nargs="+")
    ap.add_argument("--lesson", nargs="+")
    ap.add_argument("--quality", default="720p")
    ap.add_argument("--out")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--sleep", type=float, default=0.4)
    a = ap.parse_args()

    if a.list:
        for sec, title, url in CURRICULUM:
            print("%-45s %s" % (title, url))
        return

    cookie = a.cookie or (load_cookie(a.cookie_file) if a.cookie_file else None)
    items = []

    if a.embed:
        for i, u in enumerate(a.embed, 1):
            items.append(("Embeds facilitados", "Video %d" % i, u, {"embed": u}))
    else:
        targets = [(s, t, u) for s, t, u in CURRICULUM]
        if a.lesson:
            targets = [x for x in targets if any(k in x[2] for k in a.lesson)]
        for s, t, u in targets:
            emb, code = lesson_embed(u, cookie)
            sys.stderr.write("%s %s\n" % ("OK " if emb else "%-3s" % code, u))
            items.append((s, t, u, {"embed": emb} if emb else None))
            time.sleep(a.sleep)

    md = "# Curso de Guitarra Garrapatera - enlaces de video\n" + render(items) + "\n"
    if a.out:
        open(a.out, "w", encoding="utf-8").write(md)
        print("Escrito:", a.out)
    else:
        print(md)


if __name__ == "__main__":
    main()
