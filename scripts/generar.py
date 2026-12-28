"""Genera los gráficos SVG del perfil de GitHub con datos reales de la API.

Uso:   GITHUB_TOKEN=... python scripts/generar.py
Salida: carpeta assets/

Secciones (estilo app de música):
  artista.svg        encabezado con nombre, áreas y commits del año
  acerca.svg         tarjeta "Acerca de" con descripción y cifras
  playlist.svg       encabezado de la playlist de proyectos
  pista-*.svg        una fila por proyecto
  discografia.svg    título de la sección de áreas
  album-*.svg        un álbum por área de trabajo
  creditos.svg       stack técnico
  resumen.svg        "Un año en GitHub": contribuciones, racha y lenguajes
  barra.svg          barra de reproducción
"""
import json
import os
import time
import urllib.error
import urllib.request
from collections import Counter
from datetime import date, datetime, timezone
from html import escape
from pathlib import Path

USUARIO = "Matthew-Garay"
SALIDA = Path(__file__).resolve().parent.parent / "assets"
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")

MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]

# ================================================================ datos fijos
AREAS = {
    "Mantenimiento": "#F59B23",
    "Soporte técnico": "#4CB3FF",
    "Programación": "#1ED760",
    "Bases de datos": "#B49BFF",
    "Redes": "#2DD4BF",
    "Seguridad": "#FF6B8B",
}

# repo, título, descripción corta, área, tecnologías, estado, icono, colores de portada
# Orden: los destacados del portafolio primero.
PISTAS = [
    ("WeftScan", "WeftScan", "Escáner de red y auditoría de seguridad",
     "Redes", "Python", "activo", "radar", ("#0F766E", "#062925")),
    ("simulador-terminal", "Simulador de terminal", "CMD, PowerShell y Linux para practicar sin riesgo",
     "Soporte técnico", "JavaScript", "demo", "terminal", ("#334155", "#0F172A")),
    ("Microsoft-Office-Installer", "Office Installer", "Instala Office LTSC con un solo comando",
     "Soporte técnico", "PowerShell", "release", "descarga", ("#B91C1C", "#3A0A0A")),
    ("Portfolio-Matthew-Garay", "Matthew OS", "Mi portafolio con forma de escritorio Ubuntu",
     "Programación", "JavaScript", "demo", "monitor", ("#C2410C", "#431407")),
    ("SIDE-B", "SIDE-B", "Lo que suena en Windows, en un disco 3D",
     "Programación", "JavaScript", "demo", "disco", ("#7C3AED", "#2E1065")),
    ("MG-Toolkit", "MG Toolkit", "Limpieza y reparación de Windows 10 y 11",
     "Mantenimiento", "Batchfile", "release", "llave", ("#EA580C", "#431407")),
    ("qr-studio", "QR Studio", "Generador de QR con logo y colores",
     "Programación", "JavaScript", "demo", "qr", ("#16A34A", "#052E16")),
    ("Adobe-Genuine-Service-AGS-Alert", "Adobe AGS Alert", "Desactiva Adobe Genuine Service sin avisos",
     "Mantenimiento", "PowerShell", "activo", "llave-cifrado", ("#B45309", "#3B1D05")),
]

PROYECTO_REPRODUCIENDO = "WeftScan"  # debe coincidir con el nombre de la barra de reproducción

COLORES_LENGUAJE = {
    "JavaScript": "#F1E05A", "TypeScript": "#3178C6", "Python": "#3572A5",
    "PowerShell": "#5391FE", "Batch": "#C1F12E", "PHP": "#7A86B8",
    "HTML": "#E34C26", "CSS": "#8F5FD0", "Rust": "#DEA584", "Dart": "#00B4AB",
    "R": "#198CE7", "Shell": "#89E051", "Visual Basic .NET": "#945DB7",
    "Prolog": "#C0475F", "Dockerfile": "#4A9FE0",
}

# ================================================================ estilos
R_BG, R_PANEL, R_FG, R_SUB, R_VERDE, R_LINEA = "#121212", "#1E1E1E", "#FFFFFF", "#B3B3B3", "#1ED760", "#2A2A2A"
SANS = "'Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"


# ================================================================ API
def api(ruta, datos=None):
    url = ruta if ruta.startswith("http") else f"https://api.github.com{ruta}"
    cuerpo = json.dumps(datos).encode() if datos else None
    req = urllib.request.Request(url, data=cuerpo, method="POST" if datos else "GET")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "perfil-generador")
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    for intento in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except (urllib.error.URLError, ConnectionError, TimeoutError):
            if intento == 3:
                raise
            time.sleep(2 * (intento + 1))


def graphql(query, **variables):
    return api("https://api.github.com/graphql", {"query": query, "variables": variables})["data"]


def cargar_datos():
    repos = [r for r in api(f"/users/{USUARIO}/repos?per_page=100&type=owner")
             if not r["fork"] and r["name"] != USUARIO]
    nombres = {r["name"]: r for r in repos}

    # commits y última versión por repo
    for nombre in nombres:
        d = graphql("""query($o:String!,$n:String!){repository(owner:$o,name:$n){
            defaultBranchRef{target{... on Commit{history{totalCount}}}}
            releases(first:1,orderBy:{field:CREATED_AT,direction:DESC}){nodes{tagName}}}}""",
                    o=USUARIO, n=nombre)["repository"]
        ref = d["defaultBranchRef"]
        nombres[nombre]["_commits"] = ref["target"]["history"]["totalCount"] if ref else 0
        rel = d["releases"]["nodes"]
        nombres[nombre]["_version"] = rel[0]["tagName"] if rel else None

    # lenguajes por bytes
    bytes_lenguaje = Counter()
    for nombre in nombres:
        for lang, b in api(f"/repos/{USUARIO}/{nombre}/languages").items():
            bytes_lenguaje["Batch" if lang == "Batchfile" else lang] += b

    # calendario de contribuciones
    c = graphql("""query($u:String!){user(login:$u){contributionsCollection{
        totalCommitContributions restrictedContributionsCount
        contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}""",
                u=USUARIO)["user"]["contributionsCollection"]
    dias = [(date.fromisoformat(d["date"]), d["contributionCount"])
            for w in c["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    return {
        "repos": nombres,
        "lenguajes": bytes_lenguaje.most_common(),
        "commits_anio": c["totalCommitContributions"] + c["restrictedContributionsCount"],
        "contribuciones": c["contributionCalendar"]["totalContributions"],
        "semanas": [sum(d["contributionCount"] for d in w["contributionDays"])
                    for w in c["contributionCalendar"]["weeks"]],
        "dias": dias,
    }


# ================================================================ SVG básico
def txt(x, y, s, color, size, peso=400, fuente=SANS, extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" font-size="{size}" font-weight="{peso}" '
            f'font-family="{fuente}" xml:space="preserve" {extra}>{escape(str(s))}</text>')


def svg(w, h, contenido, etiqueta, estilo="", defs=""):
    # Lienzo oscuro en todas las piezas: sin esto el texto blanco se pierde en modo claro.
    fondo = f'<rect width="{w}" height="{h}" rx="12" fill="{R_BG}"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(etiqueta)}"><style>{estilo}</style><defs>{defs}</defs>{fondo}{contenido}</svg>')


def envolver(texto, max_chars):
    lineas, actual = [], ""
    for p in texto.split():
        if actual and len(actual) + 1 + len(p) > max_chars:
            lineas.append(actual)
            actual = p
        else:
            actual = f"{actual} {p}".strip()
    return lineas + ([actual] if actual else [])


def fecha_corta(d):
    return f"{d.day} {MESES[d.month - 1]} {d.year}"


# ================================================================ portadas
ICONOS = {
    "ticket": '<path d="M22 32h56v10a8 8 0 0 0 0 16v10H22V58a8 8 0 0 0 0-16z"/><path d="M38 50l8 8 16-16"/>',
    "radar": '<circle cx="50" cy="50" r="28"/><circle cx="50" cy="50" r="16"/><path d="M50 50L70 30"/><circle cx="62" cy="58" r="3" fill="#fff"/>',
    "llave": '<path d="M62 24a14 14 0 0 0-14 18L26 64a6 6 0 0 0 8 8l22-22a14 14 0 0 0 18-14l-9 9-8-2-2-8z"/>',
    "descarga": '<path d="M50 22v36M36 46l14 14 14-14M26 64v12h48V64"/>',
    "campana": '<path d="M34 64V48a16 16 0 0 1 32 0v16l6 6H28zM44 74a6 6 0 0 0 12 0"/><path d="M24 24l52 52"/>',
    "carrito": '<path d="M22 28h10l8 32h32l6-22H36"/><circle cx="44" cy="72" r="4"/><circle cx="66" cy="72" r="4"/>',
    "chat": '<path d="M24 30h38v26H40l-10 8v-8h-6z"/><path d="M68 42h8v24h-6v8l-10-8H44v-4"/>',
    "qr": ('<rect x="26" y="26" width="18" height="18"/><rect x="56" y="26" width="18" height="18"/>'
           '<rect x="26" y="56" width="18" height="18"/><path d="M56 56h6v6h-6zM68 62h6v12h-12v-6"/>'),
    "red": ('<circle cx="50" cy="28" r="7"/><circle cx="28" cy="68" r="7"/><circle cx="72" cy="68" r="7"/>'
            '<circle cx="50" cy="56" r="5"/><path d="M50 35v16M45 59l-12 6M55 59l12 6"/>'),
    "llave-cifrado": '<rect x="30" y="46" width="40" height="30" rx="4"/><path d="M38 46v-8a12 12 0 0 1 24 0v8M50 58v8"/>',
    "terminal": '<rect x="20" y="24" width="60" height="52" rx="5"/><path d="M32 42l10 8-10 8M48 60h16"/>',
    "disco": '<circle cx="50" cy="50" r="28"/><circle cx="50" cy="50" r="7"/><path d="M50 30a20 20 0 0 1 20 20"/>',
    "monitor": '<rect x="22" y="26" width="56" height="38" rx="3"/><path d="M40 76h20M50 64v12"/><path d="M44 36l14 8-6 2 4 7-3 1-4-7-5 4z" fill="#fff"/>',
}


def portada(x, y, tam, icono, colores, uid, radio=4):
    c1, c2 = colores
    escala = tam / 100
    return (f'<defs><linearGradient id="g{uid}" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            f'<rect x="{x}" y="{y}" width="{tam}" height="{tam}" rx="{radio}" fill="url(#g{uid})"/>'
            f'<g transform="translate({x} {y}) scale({escala})" fill="none" stroke="#fff" '
            f'stroke-width="5" stroke-linecap="round" stroke-linejoin="round">{ICONOS[icono]}</g>')


# ================================================================ playlist
COLS = {"num": 40, "img": 60, "titulo": 124, "area": 440, "tec": 600, "fin": 852}


def svg_playlist(total_commits):
    W, H = 880, 230
    p = [f'<rect width="{W}" height="{H}" rx="12" fill="url(#pl)"/>']
    # mosaico de portadas
    for i, pista in enumerate(PISTAS[:4]):
        x, y = 32 + (i % 2) * 80, 28 + (i // 2) * 80
        p.append(portada(x, y, 80, pista[6], pista[7], f"m{i}", 0))
    p.append(txt(214, 52, "Playlist pública", R_FG, 13, 600))
    p.append(txt(210, 108, "Proyectos", R_FG, 54, 800, extra='letter-spacing="-1.5"'))
    p.append(txt(214, 144, "Soporte, mantenimiento, redes, programación y bases de datos.", R_SUB, 14.5))
    p.append(txt(214, 172, f"Matthew Garay  •  {len(PISTAS)} proyectos  •  {total_commits} commits", R_FG, 13.5, 500))
    yc = 214
    p.append(txt(COLS["num"], yc, "#", R_SUB, 13, extra='text-anchor="end"'))
    p.append(txt(COLS["titulo"], yc, "Título", R_SUB, 13))
    p.append(txt(COLS["area"], yc, "Área", R_SUB, 13))
    p.append(txt(COLS["tec"], yc, "Tecnologías", R_SUB, 13))
    p.append(txt(COLS["fin"], yc, "Estado", R_SUB, 13, extra='text-anchor="end"'))
    p.append(f'<line x1="24" x2="{W - 24}" y1="{H - 4}" y2="{H - 4}" stroke="{R_LINEA}"/>')
    defs = (f'<linearGradient id="pl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1F3B2A"/>'
            f'<stop offset="1" stop-color="{R_BG}"/></linearGradient>')
    # botón de reproducción verde en el encabezado de la playlist
    p.append(f'<circle cx="{W - 64}" cy="112" r="26" fill="{R_VERDE}"/>'
             f'<path d="M{W - 72} 98v28l22-14z" fill="#000"/>')
    return svg(W, H, "".join(p), "Playlist de proyectos", defs=defs)


def recortar(s, n):
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def svg_pista(i, pista, repo):
    W, H = 880, 64
    nombre_repo, titulo, desc, area, tec, estado, icono, colores = pista
    p = [f'<rect width="{W}" height="{H}" fill="{R_BG}"/>']
    # La fila que suena debe ser la misma que muestra la barra de reproducción
    sonando = nombre_repo == PROYECTO_REPRODUCIENDO
    if sonando:
        for k, (x, retraso) in enumerate([(28, 0), (33.5, .35), (39, .7)]):
            p.append(f'<rect class="eq" style="animation-delay:{retraso}s" x="{x}" y="26" width="3.5" '
                     f'height="16" rx="1" fill="{R_VERDE}"/>')
    else:
        p.append(txt(COLS["num"], 38, i, R_SUB, 15, extra='text-anchor="end"'))
    p.append(portada(COLS["img"], 8, 48, icono, colores, f"p{i}"))
    p.append(txt(COLS["titulo"], 29, titulo, R_VERDE if sonando else R_FG, 16, 600))
    p.append(txt(COLS["titulo"], 49, recortar(desc, 46), R_SUB, 13))
    p.append(f'<circle cx="{COLS["area"] + 4}" cy="{34}" r="4" fill="{AREAS[area]}"/>')
    p.append(txt(COLS["area"] + 14, 38.5, area, R_SUB, 13.5))
    p.append(txt(COLS["tec"], 38.5, recortar(tec, 26), R_SUB, 13.5))
    if estado == "release":
        estado = repo.get("_version") or "release"
    color = {"en desarrollo": "#F59B23", "académico": R_SUB}.get(estado, R_VERDE)
    p.append(txt(COLS["fin"], 31, estado, color, 13, 600, extra='text-anchor="end"'))
    p.append(txt(COLS["fin"], 50, f"{repo.get('_commits', 0)} commits", R_SUB, 12, extra='text-anchor="end"'))
    estilo = ("" if not sonando else
              ".eq{transform-box:fill-box;transform-origin:center bottom;animation:eq 1.1s ease-in-out infinite}"
              "@keyframes eq{0%,100%{transform:scaleY(.35)}50%{transform:scaleY(1)}}"
              "@media (prefers-reduced-motion:reduce){.eq{animation:none}}")
    return svg(W, H, "".join(p), f"{i}. {titulo}: {desc}", estilo)


# ================================================================ resumen anual
def rachas(dias):
    mayor = actual = 0
    for _, n in dias:
        actual = actual + 1 if n else 0
        mayor = max(mayor, actual)
    hoy = 0
    cola = dias[:-1] if dias and not dias[-1][1] else dias   # hoy sin contribuir no rompe la racha
    for _, n in reversed(cola):
        if not n:
            break
        hoy += 1
    return mayor, hoy


def svg_resumen(d):
    W, H = 880, 520
    p = [f'<rect width="{W}" height="{H}" rx="12" fill="{R_BG}"/>',
         f'<rect width="{W}" height="{H}" rx="12" fill="url(#rs)"/>']
    p.append(txt(32, 58, "Un año en GitHub", R_FG, 36, 800, extra='letter-spacing="-1"'))
    p.append(txt(32, 84, "Contribuciones en GitHub durante los últimos 12 meses", R_SUB, 14.5))

    # forma de onda semanal
    semanas = d["semanas"]
    maxv = max(semanas) or 1
    x0, ancho, centro, alto = 32, W - 64, 176, 66
    paso = ancho / len(semanas)
    barras = []
    for i, v in enumerate(semanas):
        h = max(2, alto * (v / maxv) ** 0.6)
        op = 1 if v else 0.35
        barras.append(f'<rect x="{x0 + i * paso + 1:.1f}" y="{centro - h:.1f}" width="{paso - 2.5:.1f}" '
                      f'height="{2 * h:.1f}" rx="{min(2.5, (paso - 2.5) / 2):.1f}" fill="{R_VERDE}" opacity="{op}"/>')
    p.append("".join(barras))
    # meses
    inicio = d["dias"][0][0]
    vistos = set()
    for i in range(len(semanas)):
        dia = d["dias"][min(i * 7, len(d["dias"]) - 1)][0]
        if dia.month not in vistos and dia.day <= 7:
            vistos.add(dia.month)
            p.append(txt(x0 + i * paso, centro + alto + 24, MESES[dia.month - 1], R_SUB, 11.5))
    _ = inicio

    # cifras
    mayor, actual = rachas(d["dias"])
    por_dia = Counter()
    for f, n in d["dias"]:
        por_dia[f.weekday()] += n
    dia_fav = DIAS[por_dia.most_common(1)[0][0]] if por_dia else "-"
    cifras = [(d["commits_anio"], "commits"), (d["contribuciones"], "contribuciones"),
              (f"{mayor} días", "racha más larga"), (dia_fav.capitalize(), "día más productivo")]
    y = 318
    cw = (W - 64) / 4
    for i, (n, etiqueta) in enumerate(cifras):
        x = 32 + i * cw
        p.append(txt(x, y, n, R_FG, 34, 800, extra='letter-spacing="-1"'))
        p.append(txt(x, y + 24, etiqueta, R_SUB, 13))

    # lenguajes
    y = 392
    p.append(f'<line x1="32" x2="{W - 32}" y1="{y - 22}" y2="{y - 22}" stroke="{R_LINEA}"/>')
    p.append(txt(32, y + 6, "Lenguajes más usados", R_FG, 16, 700))
    total = sum(b for _, b in d["lenguajes"]) or 1
    top = d["lenguajes"][:5]
    col_w = (W - 64) / 5
    for i, (lang, b) in enumerate(top):
        x = 32 + i * col_w
        pct = b * 100 / total
        p.append(txt(x, y + 44, f"{i + 1}", R_SUB, 22, 800))
        p.append(txt(x + 26, y + 44, lang, R_FG, 15, 600))
        p.append(f'<rect x="{x}" y="{y + 60}" width="{col_w - 24:.1f}" height="4" rx="2" fill="#333"/>')
        p.append(f'<rect x="{x}" y="{y + 60}" width="{(col_w - 24) * b / top[0][1]:.1f}" '
                 f'height="4" rx="2" fill="{COLORES_LENGUAJE.get(lang, R_VERDE)}"/>')
        p.append(txt(x, y + 84, f"{pct:.0f} % del código", R_SUB, 12))
    p.append(txt(W - 32, H - 18, f"{len(d['repos'])} proyectos públicos  •  actualizado el {fecha_corta(date.today())}",
                 "#7A7A7A", 11.5, extra='text-anchor="end"'))
    defs = ('<radialGradient id="rs" cx="0.85" cy="0" r="0.9"><stop offset="0" stop-color="#1ED760" stop-opacity=".22"/>'
            '<stop offset="1" stop-color="#1ED760" stop-opacity="0"/></radialGradient>')
    return svg(W, H, "".join(p), f"Un año en GitHub: {d['commits_anio']} commits, racha de {mayor} días", defs=defs)


# ================================================================ página de artista
# Cambia a True cuando subas una foto real a tu perfil de GitHub.
USAR_FOTO = False

ICONOS.update({
    "candado": '<rect x="26" y="46" width="48" height="34" rx="6"/><path d="M36 46V36a14 14 0 0 1 28 0v10"/>',
    "codigo": '<path d="M38 32L20 50l18 18M62 32l18 18-18 18M55 26L45 74"/>',
    "base": ('<ellipse cx="50" cy="28" rx="24" ry="8"/><path d="M26 28v44c0 4 11 8 24 8s24-4 24-8V28"/>'
             '<path d="M26 50c0 4 11 8 24 8s24-4 24-8"/>'),
    "soporte": ('<path d="M26 56v-8a24 24 0 0 1 48 0v8"/><rect x="20" y="54" width="12" height="18" rx="4"/>'
                '<rect x="68" y="54" width="12" height="18" rx="4"/><path d="M74 72c0 6-8 8-18 8"/>'),
})

ALBUMES = [
    ("Mantenimiento y reparación", "llave", ("#EA580C", "#431407"), [
        "Diagnóstico de fallas de hardware y software",
        "Limpieza interna y mantenimiento preventivo",
        "Cambio de componentes: RAM, SSD y discos",
        "Formateo, respaldo y recuperación de datos",
        "Optimización y reparación de Windows",
    ]),
    ("Soporte técnico", "soporte", ("#2563EB", "#0B1E4A"), [
        "Mesa de ayuda y atención a usuarios",
        "Instalación de Windows, Office y controladores",
        "Impresoras láser y térmicas",
        "Redes LAN: cableado, VLAN y subneteo VLSM",
        "Despliegue automatizado con PowerShell",
    ]),
    ("Programación", "codigo", ("#16A34A", "#052E16"), [
        "Aplicaciones web con React, Vite y Tailwind",
        "APIs REST con Node.js y Express",
        "Autenticación JWT y permisos por rol",
        "Tiempo real con Socket.IO y WebSockets",
        "Aplicaciones de escritorio en Python",
    ]),
    ("Bases de datos", "base", ("#7C3AED", "#2E1065"), [
        "Modelado entidad-relación",
        "Normalización hasta tercera forma normal",
        "MySQL y SQL Server",
        "Transacciones y control de concurrencia",
        "Reportes y análisis con Power BI",
    ]),
    ("Redes", "red", ("#0D9488", "#042F2E"), [
        "Cableado estructurado",
        "Segmentación con VLAN",
        "Subneteo VLSM",
        "Topologías en Cisco Packet Tracer",
        "Diagnóstico de conectividad",
    ]),
    ("Seguridad", "candado", ("#BE123C", "#4C0519"), [
        "Escaneo de puertos y hosts",
        "Cifrado RSA y Diffie-Hellman",
        "Control de acceso por rol",
        "Respaldos automatizados",
        "Parches y servicios innecesarios",
    ]),
]


def foto_base64():
    if not USAR_FOTO:
        return None
    try:
        req = urllib.request.Request(f"https://github.com/{USUARIO}.png?size=360",
                                     headers={"User-Agent": "perfil-generador"})
        with urllib.request.urlopen(req, timeout=30) as r:
            import base64
            return base64.b64encode(r.read()).decode()
    except Exception:
        return None


def svg_artista(d):
    W, H = 880, 372
    p = [f'<rect width="{W}" height="{H}" rx="12" fill="url(#art)"/>',
         f'<rect width="{W}" height="{H}" rx="12" fill="url(#luz)"/>']
    cx, cy, r = 130, 160, 92
    foto = foto_base64()
    p.append(f'<circle cx="{cx}" cy="{cy + 6}" r="{r}" fill="#000" opacity=".35"/>')
    if foto:
        p.append(f'<image href="data:image/png;base64,{foto}" x="{cx - r}" y="{cy - r}" width="{2 * r}" '
                 f'height="{2 * r}" clip-path="url(#av)" preserveAspectRatio="xMidYMid slice"/>')
    else:
        p.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#mono)"/>')
        p.append(txt(cx, cy + 22, "MG", R_FG, 64, 800, extra='text-anchor="middle" letter-spacing="-2"'))
    x = 262
    # Mismo titular que el portafolio y la bio. Sin insignia de "verificado": no es una verificación real.
    p.append(txt(x, 87, "Auxiliar de soporte de TI · Desarrollador", R_FG, 14, 600))
    p.append(txt(x - 4, 168, "Matthew Garay", R_FG, 70, 800, extra='letter-spacing="-2.5"'))
    p.append(txt(x, 200, "Estudiante de Ingeniería en Sistemas Computacionales · TESCo", R_FG, 16, 600))
    p.append(txt(x, 282, "Disponible para prácticas", R_SUB, 14))
    # áreas
    ax = x
    for nombre, color in [("Mantenimiento", "#F59B23"), ("Soporte técnico", "#4CB3FF"),
                          ("Programación", "#1ED760"), ("Bases de datos", "#B49BFF")]:
        ancho = len(nombre) * 13 * 0.56 + 34
        p.append(f'<rect x="{ax}" y="226" width="{ancho:.0f}" height="30" rx="15" fill="#000" fill-opacity=".35" '
                 f'stroke="#fff" stroke-opacity=".18"/>')
        p.append(f'<circle cx="{ax + 15}" cy="241" r="4.5" fill="{color}"/>')
        p.append(txt(ax + 26, 245.5, nombre, R_FG, 13, 600))
        ax += ancho + 8
    # controles
    y = 316
    p.append(f'<circle cx="68" cy="{y}" r="28" fill="{R_VERDE}"/><path d="M60 {y - 13}v26l21-13z" fill="#000"/>')
    p.append(f'<rect x="116" y="{y - 16}" width="84" height="32" rx="16" fill="none" stroke="#fff" stroke-opacity=".6"/>')
    p.append(txt(158, y + 5, "Seguir", R_FG, 13.5, 700, extra='text-anchor="middle"'))
    p.append(f'<rect x="212" y="{y - 16}" width="110" height="32" rx="16" fill="none" stroke="#fff" stroke-opacity=".6"/>')
    p.append(txt(267, y + 5, "Compartir", R_FG, 13.5, 700, extra='text-anchor="middle"'))
    p.append(f'<g fill="{R_SUB}"><circle cx="340" cy="{y}" r="2.5"/><circle cx="350" cy="{y}" r="2.5"/>'
             f'<circle cx="360" cy="{y}" r="2.5"/></g>')
    defs = (f'<linearGradient id="art" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0F5132"/>'
            f'<stop offset=".75" stop-color="{R_BG}"/></linearGradient>'
            f'<radialGradient id="luz" cx=".15" cy=".1" r=".7"><stop offset="0" stop-color="#1ED760" stop-opacity=".28"/>'
            f'<stop offset="1" stop-color="#1ED760" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="mono" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1ED760"/>'
            f'<stop offset="1" stop-color="#0B4F2B"/></linearGradient>'
            f'<clipPath id="av"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>')
    return svg(W, H, "".join(p), "Matthew Garay: soporte técnico, mantenimiento, programación y bases de datos", defs=defs)


BIO = [
    "Perfil híbrido en TI: combino el desarrollo de software y las soluciones web con el soporte técnico. "
    "Manejo bases de datos para el análisis y el mantenimiento de hardware y software.",
    "Me distingo por un enfoque resolutivo y paciente: busco la causa raíz de cada problema "
    "y dejo la solución documentada.",
    "Especialidad principal: desarrollo de software y soporte técnico.",
]


def svg_acerca(d, n_proyectos):
    W = 880
    cx0, cy0, cw = 32, 74, W - 64
    cifras = [(str(d["commits_anio"]), "commits en el último año"),
              (str(n_proyectos), "proyectos públicos"),  # sin contar este repo de perfil
              (str(len(ALBUMES)), "áreas de trabajo")]
    lineas = [envolver(par, 92) for par in BIO]
    alto_bio = sum(len(l) * 24 for l in lineas) + (len(lineas) - 1) * 12
    ch = 28 + 100 + alto_bio + 30
    H = int(cy0 + ch + 32)
    p = [f'<rect width="{W}" height="{H}" rx="12" fill="{R_BG}"/>',
         txt(32, 50, "Acerca de", R_FG, 24, 800, extra='letter-spacing="-.5"'),
         f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="{ch}" rx="10" fill="url(#ac)"/>',
         f'<g clip-path="url(#acc)" opacity=".5">'
         f'<circle cx="{cx0 + cw - 90}" cy="{cy0 + 40}" r="120" fill="#F59B23" opacity=".35"/>'
         f'<circle cx="{cx0 + cw - 10}" cy="{cy0 + 130}" r="110" fill="#4CB3FF" opacity=".35"/>'
         f'<circle cx="{cx0 + cw - 40}" cy="{cy0 + ch - 20}" r="90" fill="#B49BFF" opacity=".3"/></g>',
         f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="{ch}" rx="10" fill="url(#acv)"/>']
    x, y = cx0 + 28, cy0 + 28
    for i, (n, etiqueta) in enumerate(cifras):
        xi = x + i * 210
        p.append(txt(xi, y + 44, n, R_FG, 44, 800, extra='letter-spacing="-1.5"'))
        p.append(txt(xi, y + 70, etiqueta, "#E0E0E0", 14))
    y += 100
    for lin in lineas:
        for l in lin:
            y += 24
            p.append(txt(x, y, l, "#F0F0F0", 15))
        y += 12
    defs = (f'<linearGradient id="ac" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#14532D"/>'
            f'<stop offset="1" stop-color="#0C2D48"/></linearGradient>'
            f'<linearGradient id="acv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="#000" stop-opacity=".45"/></linearGradient>'
            f'<clipPath id="acc"><rect x="{cx0}" y="{cy0}" width="{cw}" height="{ch}" rx="10"/></clipPath>')
    return svg(W, H, "".join(p), "Acerca de Matthew Garay. " + " ".join(BIO), defs=defs)


def svg_album(titulo, icono, colores, pistas, uid):
    W, H = 430, 334
    p = [f'<rect width="{W}" height="{H}" rx="12" fill="{R_PANEL}"/>',
         f'<rect width="{W}" height="140" rx="12" fill="url(#ab{uid})" opacity=".55"/>']
    p.append(portada(22, 22, 100, icono, colores, f"al{uid}", 6))
    # Botón de reproducción verde, como en las tarjetas de álbum de Spotify
    p.append(f'<circle cx="{W - 44}" cy="{H - 44}" r="24" fill="{R_VERDE}"/>')
    p.append(f'<path d="M{W - 50} {H - 56} L{W - 50} {H - 32} L{W - 32} {H - 44} Z" fill="{R_BG}"/>')
    p.append(txt(140, 48, "Álbum • 2026", R_FG, 12.5, 600))
    lineas = envolver(titulo, 20)
    for i, linea in enumerate(lineas):
        p.append(txt(138, 80 + i * 26, linea, R_FG, 24, 800, extra='letter-spacing="-.6"'))
    p.append(txt(140, 80 + len(lineas) * 26 + 4, f"Matthew Garay  •  {len(pistas)} canciones", R_SUB, 12.5))
    y = 166
    for i, pista in enumerate(pistas, 1):
        p.append(txt(36, y, i, R_SUB, 13.5, extra='text-anchor="end"'))
        p.append(txt(54, y, pista, R_FG, 13.5))
        y += 34
    defs = (f'<linearGradient id="ab{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{colores[0]}"/>'
            f'<stop offset="1" stop-color="{R_PANEL}"/></linearGradient>')
    # margen transparente alrededor de la tarjeta: separa cada álbum de sus vecinos
    m = 10
    return svg(W + 2 * m, H + 2 * m, f'<g transform="translate({m} {m})">' + "".join(p) + "</g>",
               f"{titulo}: " + ", ".join(pistas), defs=defs)


def svg_discografia(albumes):
    # Encabezado y álbumes en una sola imagen oscura de 2 columnas (cada álbum mide 450x354 con margen)
    cabecera = [txt(32, 44, "Discografía", R_FG, 24, 800, extra='letter-spacing="-.5"'),
                f'<rect x="714" y="18" width="134" height="34" rx="17" fill="none" stroke="{R_VERDE}" stroke-width="1.5"/>',
                txt(781, 40, "Mostrar todo", R_VERDE, 13.5, 700, extra='text-anchor="middle"')]
    W = 900
    filas = (len(albumes) + 1) // 2
    H = 70 + filas * 354
    p = [f'<rect width="{W}" height="{H}" rx="12" fill="{R_BG}"/>',
         '<g transform="translate(10 0)">' + "".join(cabecera) + "</g>"]
    for i, alb in enumerate(albumes):
        x, y = (i % 2) * 450, 70 + (i // 2) * 354
        p.append(alb.replace('<svg xmlns="http://www.w3.org/2000/svg" width="450" height="354"',
                             f'<svg x="{x}" y="{y}" width="450" height="354"', 1))
    return svg(W, H, "".join(p), "Discografía")


def svg_seccion(titulo, subtitulo=""):
    W, H = 880, 70
    p = [f'<rect width="{W}" height="{H}" rx="12" fill="{R_BG}"/>',
         txt(32, 44, titulo, R_FG, 24, 800, extra='letter-spacing="-.5"')]
    # botón "Mostrar todo" de Spotify, en verde y con contorno
    p.append(f'<rect x="{W - 166}" y="18" width="134" height="34" rx="17" fill="none" stroke="{R_VERDE}" stroke-width="1.5"/>')
    p.append(txt(W - 99, 40, "Mostrar todo", R_VERDE, 13.5, 700, extra='text-anchor="middle"'))
    return svg(W, H, "".join(p), titulo)


def svg_contacto_encabezado():
    W, H = 880, 70
    p = [txt(32, 44, "Contacto", R_FG, 24, 800, extra='letter-spacing="-.5"'),
         txt(W - 32, 44, "Escríbeme o revisa mi trabajo", R_SUB, 13.5, extra='text-anchor="end"')]
    return svg(W, H, "".join(p), "Contacto")


GMAIL_TRAZO = ("M24 5.457v13.909c0 .904-.732 1.636-1.636 1.636h-3.819V11.73L12 16.64l-6.545-4.91v9.273H1.636A1.636 "
               "1.636 0 0 1 0 19.366V5.457c0-2.023 2.309-3.178 3.927-1.964L5.455 4.64 12 9.548l6.545-4.91 1.528-1.145"
               "C21.69 2.28 24 3.434 24 5.457z")
LINKEDIN_TRAZO = ("M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046"
                  "c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 "
                  "2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 "
                  "0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z")


def logo_gmail(x, y, t=28):
    # icono oficial de Gmail (simple-icons), a tamaño t
    return f'<g transform="translate({x} {y}) scale({t / 24:.4f})"><path fill="#EA4335" d="{GMAIL_TRAZO}"/></g>'


def logo_linkedin(x, y, t=28):
    # icono oficial de LinkedIn (simple-icons), a tamaño t
    return (f'<g transform="translate({x} {y}) scale({t / 24:.4f})"><path fill="#0A66C2" fill-rule="evenodd" '
            f'd="{LINKEDIN_TRAZO}"/></g>')


def svg_contacto_columna(etiqueta, valor, logo=None):
    W, H = 432, 96
    logo = logo or (logo_gmail if etiqueta == "Correo" else logo_linkedin)
    p = [logo(24, 34, 28),
         txt(68, 44, etiqueta, R_VERDE, 15, 700),
         txt(68, 68, valor, R_FG, 14, 500)]
    return svg(W, H, "".join(p), f"{etiqueta}: {valor}")


TECNOLOGIAS_CHIPS = ["Java", "Node.js", "Python", "C", "C#", "PowerShell", "React", "TypeScript", "HTML/CSS",
                     "MySQL", "SQL Server", "Linux", "Windows", "Git", "PHP", "GitHub", "TeamViewer"]


def svg_tecnologias():
    W = 880
    p = [txt(32, 50, "Tecnologías", R_FG, 24, 800, extra='letter-spacing="-.5"')]
    x, y = 32, 84
    for nombre in TECNOLOGIAS_CHIPS:
        ancho = len(nombre) * 8.2 + 32
        if x + ancho > W - 32:
            x, y = 32, y + 42
        p.append(f'<rect x="{x:.1f}" y="{y}" width="{ancho:.0f}" height="30" rx="15" fill="{R_PANEL}" stroke="{R_LINEA}"/>')
        p.append(txt(x + ancho / 2, y + 20, nombre, R_FG, 13, 600, extra='text-anchor="middle"'))
        x += ancho + 10
    H = int(y + 30 + 24)
    return svg(W, H, f'<rect width="{W}" height="{H}" rx="12" fill="{R_BG}"/>' + "".join(p), "Tecnologías")

def svg_creditos():
    W = 880
    grupos = [
        ("Producido por", "Matthew Garay"),
        ("Backend y bases de datos", "Node.js, Express, PHP, Python, Java, C, C#, MySQL, SQL Server"),
        ("Frontend y UI", "React, TypeScript, JavaScript, Tailwind CSS, Vite, HTML/CSS, Bootstrap, Flutter"),
        ("Infraestructura y soporte TI", "Windows, Windows Server, Linux, PowerShell, Batch, Git, TeamViewer, "
         "AWS, Cisco Packet Tracer"),
        ("Herramientas", "Git, GitHub, VS Code, Visual Studio, Postman, Power BI, Excel"),
    ]
    col_w = (W - 64 - 32) / 2
    p = [txt(32, 50, "Créditos", R_FG, 24, 800, extra='letter-spacing="-.5"')]
    alturas = [0, 0]
    for i, (rol, valor) in enumerate(grupos):
        c = i % 2
        x = 32 + c * (col_w + 32)
        y = 92 + alturas[c]  # primera fila justo debajo del título
        p.append(txt(x, y, rol, R_FG, 15, 700))
        lineas = envolver(valor, 54)
        for j, l in enumerate(lineas):
            p.append(txt(x, y + 22 + j * 19, l, R_SUB, 13.5))
        alturas[c] += 22 + len(lineas) * 19 + 22
    H = int(92 + max(alturas) + 6)
    return svg(W, H, f'<rect width="{W}" height="{H}" rx="12" fill="{R_BG}"/>' + "".join(p), "Créditos: stack técnico")


def svg_barra(n_proyectos, total_commits):
    W, H = 880, 88
    p = [f'<rect width="{W}" height="{H}" rx="12" fill="#000"/>',
         f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="12" fill="none" stroke="#282828"/>']
    # Reproduce WeftScan: portada del proyecto y su nombre
    p.append(portada(16, 22, 44, "radar", ("#0F766E", "#062925"), "bar0", 5))
    p.append(txt(72, 40, PROYECTO_REPRODUCIENDO, R_FG, 14, 600))
    p.append(txt(72, 60, "Reproduciendo ahora", R_SUB, 12.5))
    p.append(f'<path d="M158 33a6 6 0 0 1 9 0 6 6 0 0 1 9 0c0 6-9 12-9 12s-9-6-9-12z" fill="{R_VERDE}"/>')
    cx = W / 2
    p.append(f'<g stroke="{R_SUB}" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">'
             f'<path d="M{cx - 100} 26h5l12 12h7M{cx - 100} 38h5l12-12h7M{cx - 80} 22l4 4-4 4M{cx - 80} 34l4 4-4 4" stroke="{R_VERDE}"/>'
             f'<path d="M{cx - 44} 25v14M{cx - 30} 25l-11 7 11 7z" fill="{R_SUB}"/>'
             f'<path d="M{cx + 44} 25v14M{cx + 30} 25l11 7-11 7z" fill="{R_SUB}"/>'
             f'<path d="M{cx + 74} 30v-2a4 4 0 0 1 4-4h14l-3-3M{cx + 96} 34v2a4 4 0 0 1-4 4H{cx + 78}l3 3"/></g>')
    p.append(f'<circle cx="{cx}" cy="32" r="16" fill="#fff"/><path d="M{cx - 5} 25v14M{cx + 5} 25v14" '
             f'stroke="#000" stroke-width="3.2" stroke-linecap="round"/>')
    bx, bw = cx - 170, 340
    p.append(f'<rect x="{bx}" y="62" width="{bw}" height="4" rx="2" fill="#4D4D4D"/>')
    p.append(f'<rect class="avance" x="{bx}" y="62" width="{bw}" height="4" rx="2" fill="#fff"/>')
    p.append(txt(bx + bw + 12, 68, f"{total_commits} commits", R_SUB, 11))
    vx = W - 150
    p.append(f'<g fill="none" stroke="{R_SUB}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
             f'<path d="M{vx} 40h5l7 6V26l-7 6h-5z" fill="{R_SUB}"/><path d="M{vx + 17} 31a5 5 0 0 1 0 6"/></g>')
    p.append(f'<rect x="{vx + 30}" y="34" width="96" height="4" rx="2" fill="#4D4D4D"/>')
    p.append(f'<rect x="{vx + 30}" y="34" width="70" height="4" rx="2" fill="#fff"/>')
    estilo = (".avance{transform-box:fill-box;transform-origin:left center;transform:scaleX(.62);"
              "animation:avanzar 45s linear infinite}"
              "@keyframes avanzar{from{transform:scaleX(.02)}to{transform:scaleX(1)}}"
              "@media (prefers-reduced-motion:reduce){.avance{animation:none}}")
    return svg(W, H, "".join(p), "Reproduciendo: Proyectos de Matthew Garay", estilo)


# ================================================================ main
def main():
    SALIDA.mkdir(exist_ok=True)
    # Solo se borran las pistas (su número cambia). tecnologias.svg y contacto-*.svg se editan a mano: no se tocan.
    for viejo in SALIDA.glob("pista-*.svg"):
        viejo.unlink()
    d = cargar_datos()
    repos = d["repos"]
    (SALIDA / "artista.svg").write_text(svg_artista(d), encoding="utf-8")
    (SALIDA / "acerca.svg").write_text(svg_acerca(d, len(repos)), encoding="utf-8")
    albumes = []
    for i, (titulo, icono, colores, pistas) in enumerate(ALBUMES, 1):
        albumes.append(svg_album(titulo, icono, colores, pistas, i))
        (SALIDA / f"album-{i}.svg").write_text(albumes[-1], encoding="utf-8")
    # una sola imagen de fondo oscuro: sin huecos claros entre álbumes en modo claro
    (SALIDA / "discografia.svg").write_text(svg_discografia(albumes), encoding="utf-8")
    (SALIDA / "creditos.svg").write_text(svg_creditos(), encoding="utf-8")
    total = sum(repos.get(pista[0], {}).get("_commits", 0) for pista in PISTAS)
    (SALIDA / "barra.svg").write_text(svg_barra(len(PISTAS), total), encoding="utf-8")
    (SALIDA / "playlist.svg").write_text(svg_playlist(total), encoding="utf-8")
    for i, pista in enumerate(PISTAS, 1):
        (SALIDA / f"pista-{i:02d}.svg").write_text(svg_pista(i, pista, repos.get(pista[0], {})), encoding="utf-8")
    (SALIDA / "resumen.svg").write_text(svg_resumen(d), encoding="utf-8")
    (SALIDA / "contacto.svg").write_text(svg_contacto_encabezado(), encoding="utf-8")
    print("listo:", d["commits_anio"], "commits,", d["contribuciones"], "contribuciones,", len(repos), "repos")


if __name__ == "__main__":
    main()
