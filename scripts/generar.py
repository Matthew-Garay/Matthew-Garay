"""Genera el perfil de GitHub (README.md + assets/*.svg) con datos reales de la API.

Uso:    GITHUB_TOKEN=$(gh auth token) PERFIL_CORREO=tu@correo python scripts/generar.py
Salida: README.md y carpeta assets/

El perfil imita la página de un artista en un reproductor de música, pero el contenido
importante (proyectos, bio, stack, contacto) es texto Markdown real: se puede buscar,
copiar y leer en el móvil. Las imágenes son solo las piezas que no se pueden hacer con texto:
  cabecera.svg      página de artista con la actividad del año como forma de onda
  controles.svg     reproducir / aleatorio / seguir
  portada-*.svg     portadas pequeñas de cada proyecto (tabla Populares)
  sonando.svg       ecualizador animado de la pista que suena
  lanzamiento.svg   último release publicado en cualquier repo
  letra.svg         código real de Precision HelpDesk cantado en modo karaoke
  album-*.svg       una portada por área de trabajo
  resumen.svg       el año en GitHub
  barra.svg         barra de reproducción
"""
import base64
import json
import os
import time
import urllib.error
import urllib.request
from collections import Counter
from datetime import date
from html import escape
from pathlib import Path

USUARIO = "Matthew-Garay"
RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "assets"
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
CORREO = os.environ.get("PERFIL_CORREO", "").strip()   # opcional: enlace de correo en Contacto
GH = f"https://github.com/{USUARIO}"

# Cambia a True cuando subas una foto real a tu perfil de GitHub.
USAR_FOTO = False

MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]

# Paleta del reproductor
C = {
    "bg": "#121212", "panel": "#181818", "elev": "#282828", "fg": "#FFFFFF", "sub": "#B3B3B3",
    "gris": "#727272", "verde": "#1ED760", "linea": "#2A2A2A",
    "letra_bg": "#5B231F", "letra_txt": "#F2A99C",
}
SANS = "'Circular','Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"

# ================================================================ contenido
# repo, título, descripción, stack, icono, colores de portada, demo
PISTAS = [
    ("Precision-Truck-Parts---Help-Desk", "Precision HelpDesk", "Mesa de ayuda e inventario de TI, en prueba piloto en una empresa",
     "React, Node.js, MySQL, Socket.IO", "ticket", ("#EA580C", "#431407"), None),
    ("WeftScan", "WeftScan", "Escáner de red y auditoría de puertos para Windows",
     "Python, CustomTkinter", "radar", ("#0F766E", "#062925"), None),
    ("resiliente-chat", "Resiliente Chat", "Chat efímero con cifrado de extremo a extremo",
     "Node.js, WebSockets, Docker", "chat", ("#7C3AED", "#2E1065"), None),
    ("qr-studio", "QR Studio", "Generador de QR con logo, patrones y degradados",
     "JavaScript, HTML, CSS", "qr", ("#0EA5E9", "#0C2A3F"), "https://matthew-garay.github.io/qr-studio/"),
    ("Microsoft-Office-Installer", "Office Installer", "Instala Office LTSC con un solo comando",
     "PowerShell", "descarga", ("#B91C1C", "#3A0A0A"), "https://matthew-garay.github.io/Microsoft-Office-Installer/"),
    ("MG-Toolkit", "MG Toolkit", "Limpieza, optimización y reparación de Windows 10/11",
     "Batch", "llave", ("#CA8A04", "#3B2A05"), None),
]

# título, icono, colores, repo que lo representa, canciones
ALBUMES = [
    ("Mantenimiento", "llave", ("#EA580C", "#431407"), "MG-Toolkit", [
        "Diagnóstico de fallas de hardware y software", "Mantenimiento preventivo",
        "Cambio de RAM, SSD y discos", "Respaldo y recuperación de datos", "Reparación de Windows"]),
    ("Soporte técnico", "soporte", ("#2563EB", "#0B1E4A"), "Microsoft-Office-Installer", [
        "Mesa de ayuda y atención a usuarios", "Instalación de Windows, Office y controladores",
        "Impresoras láser y térmicas", "Despliegue con PowerShell", "Alta de equipos nuevos"]),
    ("Programación", "codigo", ("#16A34A", "#052E16"), "Precision-Truck-Parts---Help-Desk", [
        "Aplicaciones web con React y Vite", "APIs REST con Node.js y Express",
        "Autenticación JWT y permisos por rol", "Tiempo real con Socket.IO", "Escritorio con Python"]),
    ("Bases de datos", "base", ("#7C3AED", "#2E1065"), "Precision-Truck-Parts---Help-Desk", [
        "Modelado entidad-relación", "Normalización a tercera forma normal", "MySQL y SQL Server",
        "Transacciones y bloqueo de filas", "Reportes con Power BI"]),
    ("Redes", "red", ("#0F766E", "#062925"), "Redtech", [
        "Cableado estructurado", "Segmentación con VLAN", "Subneteo VLSM",
        "Topologías en Cisco Packet Tracer", "Diagnóstico de conectividad"]),
    ("Seguridad", "candado", ("#BE123C", "#3B0A1B"), "WeftScan", [
        "Escaneo de puertos y hosts", "Cifrado RSA y Diffie-Hellman", "Control de acceso por rol",
        "Respaldos automatizados", "Parches y servicios innecesarios"]),
]

COLORES_LENGUAJE = {
    "JavaScript": "#F1E05A", "TypeScript": "#3178C6", "Python": "#3572A5",
    "PowerShell": "#5391FE", "Batch": "#C1F12E", "PHP": "#7A86B8",
    "HTML": "#E34C26", "CSS": "#8F5FD0", "Rust": "#DEA584", "Dart": "#00B4AB",
    "Shell": "#89E051", "Dockerfile": "#4A9FE0",
}

# ---------------------------------------------------------------- letra (código real)
LETRA_REPO = "Precision-Truck-Parts---Help-Desk"
LETRA_ARCHIVO = "server/controllers/inventario-controller.js"
LETRA_LINEAS = "L61-L87"
LETRA = [
    "await conn.beginTransaction();",
    "const [[ins]] = await conn.query(",
    '  "SELECT id_insumo, nombre, stock, control_serie',
    '   FROM insumo WHERE id_insumo = ? FOR UPDATE"',
    ");",
    "if (!ins) {",
    "  await conn.rollback();",
    '  return res.status(404).json({ error: "Insumo no encontrado" });',
    "}",
    "const stock_anterior = ins.stock ?? 0;",
    "const stock_nuevo    = stock_anterior + cantidad;",
    'await conn.query("UPDATE insumo SET stock = ? ...", [stock_nuevo]);',
    "// registra el movimiento con stock anterior y nuevo",
    "await conn.commit();",
]
LETRA_CODIGO = '''await conn.beginTransaction();

const [[ins]] = await conn.query(
  "SELECT id_insumo, nombre, stock, control_serie FROM insumo WHERE id_insumo = ? FOR UPDATE", [id_insumo]
);
if (!ins) {
  await conn.rollback();
  return res.status(404).json({ error: "Insumo no encontrado" });
}

const stock_anterior = ins.stock ?? 0;
const stock_nuevo    = stock_anterior + cantidad;
await conn.query("UPDATE insumo SET stock = ? WHERE id_insumo = ?", [stock_nuevo, id_insumo]);

const id_movimiento = await MovimientoInventario.registrar(conn, {
  id_insumo, tipo: "Entrada", cantidad, stock_anterior, stock_nuevo, id_empleado: idAdmin, /* … */
});

await conn.commit();'''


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
    for nombre in nombres:
        d = graphql("""query($o:String!,$n:String!){repository(owner:$o,name:$n){
            defaultBranchRef{target{... on Commit{history{totalCount}}}}
            releases(first:1,orderBy:{field:CREATED_AT,direction:DESC}){nodes{tagName publishedAt url releaseAssets{totalCount}}}}}""",
                    o=USUARIO, n=nombre)["repository"]
        ref = d["defaultBranchRef"]
        nombres[nombre]["_commits"] = ref["target"]["history"]["totalCount"] if ref else 0
        rel = d["releases"]["nodes"]
        nombres[nombre]["_release"] = rel[0] if rel else None

    bytes_lenguaje = Counter()
    for nombre in nombres:
        for lang, b in api(f"/repos/{USUARIO}/{nombre}/languages").items():
            bytes_lenguaje["Batch" if lang == "Batchfile" else lang] += b

    c = graphql("""query($u:String!){user(login:$u){contributionsCollection{
        totalCommitContributions restrictedContributionsCount
        contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}""",
                u=USUARIO)["user"]["contributionsCollection"]
    matriz = [[(date.fromisoformat(d["date"]), d["contributionCount"]) for d in w["contributionDays"]]
              for w in c["contributionCalendar"]["weeks"]]
    return {
        "repos": nombres,
        "lenguajes": bytes_lenguaje.most_common(),
        "commits_anio": c["totalCommitContributions"] + c["restrictedContributionsCount"],
        "contribuciones": c["contributionCalendar"]["totalContributions"],
        "matriz": matriz,
        "semanas": [sum(v for _, v in sem) for sem in matriz],
        "dias": [x for sem in matriz for x in sem],
    }


# ================================================================ SVG básico
def txt(x, y, s, color, size, peso=400, extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" font-size="{size}" font-weight="{peso}" '
            f'font-family="{SANS}" xml:space="preserve" {extra}>{escape(str(s))}</text>')


def svg(w, h, contenido, etiqueta, estilo="", defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(etiqueta)}"><title>{escape(etiqueta)}</title>'
            f'<style>{estilo}</style><defs>{defs}</defs>{contenido}</svg>')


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
    "radar": '<circle cx="50" cy="50" r="28"/><circle cx="50" cy="50" r="16"/><path d="M50 50L70 30"/>',
    "llave": '<path d="M62 24a14 14 0 0 0-14 18L26 64a6 6 0 0 0 8 8l22-22a14 14 0 0 0 18-14l-9 9-8-2-2-8z"/>',
    "descarga": '<path d="M50 22v36M36 46l14 14 14-14M26 64v12h48V64"/>',
    "chat": '<path d="M24 30h38v26H40l-10 8v-8h-6z"/><path d="M68 42h8v24h-6v8l-10-8H44v-4"/>',
    "qr": ('<rect x="26" y="26" width="18" height="18"/><rect x="56" y="26" width="18" height="18"/>'
           '<rect x="26" y="56" width="18" height="18"/><path d="M56 56h6v6h-6zM68 62h6v12h-12v-6"/>'),
    "red": ('<circle cx="50" cy="28" r="7"/><circle cx="28" cy="68" r="7"/><circle cx="72" cy="68" r="7"/>'
            '<circle cx="50" cy="56" r="5"/><path d="M50 35v16M45 59l-12 6M55 59l12 6"/>'),
    "candado": '<rect x="30" y="46" width="40" height="30" rx="4"/><path d="M38 46v-8a12 12 0 0 1 24 0v8M50 58v8"/>',
    "codigo": '<path d="M38 32L20 50l18 18M62 32l18 18-18 18M55 26L45 74"/>',
    "base": ('<ellipse cx="50" cy="28" rx="24" ry="8"/><path d="M26 28v44c0 4 11 8 24 8s24-4 24-8V28"/>'
             '<path d="M26 50c0 4 11 8 24 8s24-4 24-8"/>'),
    "soporte": ('<path d="M26 56v-8a24 24 0 0 1 48 0v8"/><rect x="20" y="54" width="12" height="18" rx="4"/>'
                '<rect x="68" y="54" width="12" height="18" rx="4"/><path d="M74 72c0 6-8 8-18 8"/>'),
}


def portada(x, y, tam, icono, colores, uid, radio=4, trazo=5):
    c1, c2 = colores
    return (f'<defs><linearGradient id="g{uid}" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            f'<rect x="{x}" y="{y}" width="{tam}" height="{tam}" rx="{radio}" fill="url(#g{uid})"/>'
            f'<g transform="translate({x} {y}) scale({tam / 100})" fill="none" stroke="#fff" '
            f'stroke-width="{trazo}" stroke-linecap="round" stroke-linejoin="round">{ICONOS[icono]}</g>')


def foto_base64():
    if not USAR_FOTO:
        return None
    req = urllib.request.Request(f"{GH}.png?size=360", headers={"User-Agent": "perfil-generador"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return base64.b64encode(r.read()).decode()


def monograma(cx, cy, r):
    foto = foto_base64()
    if foto:
        return (f'<clipPath id="av"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
                f'<image href="data:image/png;base64,{foto}" x="{cx - r}" y="{cy - r}" width="{2 * r}" '
                f'height="{2 * r}" clip-path="url(#av)" preserveAspectRatio="xMidYMid slice"/>')
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#1F6F43"/>'
            + txt(cx, cy + r * .3, "MG", "#FFFFFF", r * .85, 800, 'text-anchor="middle" letter-spacing="-1"'))


# ================================================================ piezas
def svg_cabecera(d):
    """Página de artista. La forma de onda del fondo son las contribuciones reales de cada semana."""
    W, H = 880, 300
    semanas = d["semanas"]
    maxv = max(semanas) or 1
    paso = W / len(semanas)
    onda = []
    for i, v in enumerate(semanas):
        h = 6 + 150 * (v / maxv) ** .6
        onda.append(f'<rect x="{i * paso + 1:.1f}" y="{H - h:.1f}" width="{paso - 2:.1f}" height="{h:.1f}" '
                    f'rx="1.5" fill="{C["verde"]}" opacity="{.10 + .22 * (v / maxv):.2f}"/>')
    contrib = f"{d['contribuciones']:,}".replace(",", " ")
    p = [f'<rect width="{W}" height="{H}" rx="12" fill="url(#fondo)"/>',
         f'<g clip-path="url(#marco)">{"".join(onda)}</g>',
         f'<rect width="{W}" height="{H}" rx="12" fill="url(#velo)"/>',
         txt(40, 128, "Soporte de TI y desarrollo de software", C["fg"], 15, 600),
         txt(36, 214, "Matthew Garay", C["fg"], 88, 800, 'letter-spacing="-1.5"'),
         txt(40, 256, f"{contrib} contribuciones en el último año", C["fg"], 16, 500)]
    defs = (f'<linearGradient id="fondo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3D3D3D"/>'
            f'<stop offset="1" stop-color="#181818"/></linearGradient>'
            f'<linearGradient id="velo" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity=".55"/>'
            f'<stop offset=".7" stop-color="#000" stop-opacity="0"/></linearGradient>'
            f'<clipPath id="marco"><rect width="{W}" height="{H}" rx="12"/></clipPath>')
    return svg(W, H, "".join(p), f"Matthew Garay: soporte de TI y desarrollo de software. "
                                 f"{d['contribuciones']} contribuciones en el último año.", defs=defs)


def svg_controles():
    W, H = 880, 92
    y = H / 2
    p = [f'<rect width="{W}" height="{H}" rx="12" fill="{C["bg"]}"/>',
         f'<circle cx="64" cy="{y}" r="30" fill="{C["verde"]}"/>',
         f'<path d="M55 {y - 13}v26l22-13z" fill="#000"/>',
         portada(116, y - 24, 48, "ticket", PISTAS[0][5], "ctl", 6),
         f'<rect x="116.5" y="{y - 23.5}" width="47" height="47" rx="6" fill="none" stroke="#fff" stroke-opacity=".5"/>',
         f'<g fill="none" stroke="{C["sub"]}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
         f'<path d="M190 {y - 8}h6l14 16h7M190 {y + 8}h6l14-16h7M213 {y - 12}l4 4-4 4M213 {y + 4}l4 4-4 4"/></g>',
         f'<rect x="246.5" y="{y - 16.5}" width="106" height="33" rx="16.5" fill="none" stroke="{C["gris"]}"/>',
         txt(299.5, y + 5, "Seguir", C["fg"], 14, 700, 'text-anchor="middle"'),
         "".join(f'<circle cx="{384 + k * 9}" cy="{y}" r="2.4" fill="{C["sub"]}"/>' for k in range(3)),
         txt(W - 32, y + 5, "Lista", C["sub"], 14, 600, 'text-anchor="end"')]
    return svg(W, H, "".join(p), "Reproducir: ver todos los repositorios")


def svg_portada_proyecto(pista, uid):
    return svg(56, 56, portada(0, 0, 56, pista[4], pista[5], uid, 6, 6), pista[1])


def svg_sonando():
    p = "".join(f'<rect class="eq" style="animation-delay:{r}s" x="{x}" y="2" width="3" height="14" rx="1" '
                f'fill="{C["verde"]}"/>' for x, r in [(1, 0), (6.5, .35), (12, .7)])
    estilo = (".eq{transform-box:fill-box;transform-origin:center bottom;animation:eq 1.1s ease-in-out infinite}"
              "@keyframes eq{0%,100%{transform:scaleY(.3)}50%{transform:scaleY(1)}}"
              "@media (prefers-reduced-motion:reduce){.eq{animation:none}}")
    return svg(16, 16, p, "Sonando ahora", estilo)


# portadas de repos que no están en Populares pero pueden salir como lanzamiento
PORTADAS_EXTRA = {"Adobe-Genuine-Service-AGS-Alert": ("Adobe AGS Alert", "candado", ("#B45309", "#3B1D05"))}


def datos_portada(repo):
    if repo in PORTADAS_EXTRA:
        return PORTADAS_EXTRA[repo]
    for pista in PISTAS:
        if pista[0] == repo:
            return pista[1], pista[4], pista[5]
    for _, icono, colores, r, _ in ALBUMES:
        if r == repo:
            return repo.replace("-", " "), icono, colores
    return repo.replace("-", " "), "codigo", ("#16A34A", "#052E16")


def svg_lanzamiento(repo, rel):
    W, H = 880, 300
    titulo, icono, colores = datos_portada(repo)
    publicado = date.fromisoformat(rel["publishedAt"][:10])
    n = rel["releaseAssets"]["totalCount"]
    archivos = "1 archivo" if n == 1 else f"{n} archivos"
    x = 236
    p = [f'<rect width="{W}" height="{H}" rx="12" fill="{C["bg"]}"/>',
         monograma(56, 52, 24),
         txt(94, 45, "Nuevo lanzamiento de", C["sub"], 13.5, 500),
         txt(94, 72, "Matthew Garay", C["fg"], 24, 800, 'letter-spacing="-.6"'),
         portada(32, 100, 176, icono, colores, "lz", 6, 4),
         txt(x, 176, f"Sencillo • {fecha_corta(publicado)} • {archivos}", C["sub"], 15),
         txt(x, 214, f"{titulo} {rel['tagName']}", C["fg"], 30, 800, 'letter-spacing="-1"'),
         f'<circle cx="{x + 20}" cy="252" r="20" fill="#fff"/><path d="M{x + 14} 242v20l16-10z" fill="#000"/>',
         f'<circle cx="{x + 76}" cy="252" r="13" fill="none" stroke="{C["sub"]}" stroke-width="2"/>'
         f'<path d="M{x + 76} 246v12M{x + 70} 252h12" stroke="{C["sub"]}" stroke-width="2" stroke-linecap="round"/>']
    return svg(W, H, "".join(p), f"Nuevo lanzamiento: {titulo} {rel['tagName']}, {fecha_corta(publicado)}")


def svg_letra():
    """Karaoke: cada línea de código se ilumina por turno y la letra sube, como la vista de letras."""
    W, H = 880, 440
    lh, y_activa, n = 54, 150, len(LETRA)
    t, pausa = 1.5, 2.0                      # segundos por línea y pausa al final
    ciclo = n * t + pausa
    lineas = []
    for i, linea in enumerate(LETRA):
        talla = 27 if len(linea) <= 48 else 22
        lineas.append(f'<text class="l" style="animation-delay:{i * t:.2f}s" x="56" y="{y_activa + i * lh}" '
                      f'font-size="{talla}" font-weight="800" font-family="{SANS}" xml:space="preserve" '
                      f'letter-spacing="-.4">{escape(linea)}</text>')
    # desplazamiento (SMIL, funciona dentro de <img>): quieto en cada línea y sube al pasar a la siguiente
    tiempos, valores = [], []
    for i in range(n):
        tiempos += [i * t / ciclo, (i * t + t - .45) / ciclo]
        valores += [f"0 {-i * lh}"] * 2
    tiempos.append(1)
    valores.append(f"0 {-(n - 1) * lh}")
    rollo = (f'<animateTransform attributeName="transform" type="translate" dur="{ciclo:.2f}s" '
             f'repeatCount="indefinite" keyTimes="{";".join(f"{x:.4f}" for x in tiempos)}" '
             f'values="{";".join(valores)}"/>')
    on = t / ciclo * 100
    estilo = (f".l{{fill:{C['letra_txt']};animation:canta {ciclo:.2f}s infinite}}"
              f"@keyframes canta{{0%,{on - .01:.2f}%{{fill:#fff}}{on:.2f}%,100%{{fill:{C['letra_txt']}}}}}"
              f"@media (prefers-reduced-motion:reduce){{.l{{animation:none;fill:#fff}}"
              f".rollo{{transform:translate(0,0)!important}}}}")
    p = [f'<rect width="{W}" height="{H}" rx="12" fill="{C["letra_bg"]}"/>',
         txt(56, 50, f"Precision HelpDesk • {LETRA_ARCHIVO}", C["fg"], 13.5, 500, 'opacity=".7"'),
         f'<g mask="url(#fundido)"><g class="rollo">{rollo}{"".join(lineas)}</g></g>']
    defs = (f'<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".22" stop-color="#fff"/>'
            f'<stop offset=".82" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            f'<mask id="fundido"><rect y="66" width="{W}" height="{H - 86}" fill="url(#fade)"/></mask>')
    return svg(W, H, "".join(p), "Letra: fragmento real de Precision HelpDesk que bloquea la fila del inventario con "
                                 "SELECT FOR UPDATE antes de cambiar el stock", estilo, defs)


def svg_album(i, titulo, icono, colores):
    T = 300
    c1, c2 = colores
    p = [f'<rect width="{T}" height="{T}" rx="8" fill="url(#a{i})"/>',
         f'<g transform="translate(150 22) scale(1.45)" fill="none" stroke="#fff" stroke-opacity=".9" stroke-width="3.2" '
         f'stroke-linecap="round" stroke-linejoin="round">{ICONOS[icono]}</g>',
         txt(22, 40, "MG", "#FFFFFF", 15, 800, 'opacity=".85"')]
    partes = envolver(titulo, 11)
    talla = min(40, 255 / (.6 * max(len(x) for x in partes)))   # que la palabra más larga quepa
    for k, linea in enumerate(partes):
        p.append(txt(20, T - 26 - (len(partes) - 1 - k) * talla, linea, "#FFFFFF", round(talla, 1), 800,
                     'letter-spacing="-1"'))
    defs = (f'<linearGradient id="a{i}" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="{c1}"/>'
            f'<stop offset="1" stop-color="{c2}"/></linearGradient>')
    return svg(T, T, "".join(p), f"Álbum {titulo}", defs=defs)


def rango_anios(matriz):
    y0, y1 = matriz[0][0][0].year, matriz[-1][-1][0].year
    return str(y0) if y0 == y1 else f"{y0}–{y1}"


def racha_mayor(dias):
    mayor = actual = 0
    for _, n in dias:
        actual = actual + 1 if n else 0
        mayor = max(mayor, actual)
    return mayor


def svg_resumen(d):
    W, H = 880, 470
    p = [f'<rect width="{W}" height="{H}" rx="12" fill="{C["panel"]}"/>',
         f'<rect width="{W}" height="{H}" rx="12" fill="url(#rs)"/>',
         txt(32, 58, "Tu año en GitHub", C["fg"], 34, 800, 'letter-spacing="-1.2"'),
         txt(32, 84, f"Cada barra es una semana • {rango_anios(d['matriz'])}", C["sub"], 14)]
    semanas = d["semanas"]
    maxv = max(semanas) or 1
    x0, ancho, centro, alto = 32, W - 64, 168, 58
    paso = ancho / len(semanas)
    for i, v in enumerate(semanas):
        h = max(2, alto * (v / maxv) ** .6)
        p.append(f'<rect x="{x0 + i * paso + 1:.1f}" y="{centro - h:.1f}" width="{paso - 2.5:.1f}" '
                 f'height="{2 * h:.1f}" rx="1.5" fill="{C["verde"]}" opacity="{1 if v else .3}"/>')
    vistos = set()
    for i in range(len(semanas)):
        dia = d["dias"][min(i * 7, len(d["dias"]) - 1)][0]
        if dia.month not in vistos and dia.day <= 7:
            vistos.add(dia.month)
            p.append(txt(x0 + i * paso, centro + alto + 24, MESES[dia.month - 1], C["sub"], 11.5))
    por_dia = Counter()
    for f, n in d["dias"]:
        por_dia[f.weekday()] += n
    cifras = [(d["commits_anio"], "commits"), (d["contribuciones"], "contribuciones"),
              (f"{racha_mayor(d['dias'])} días", "racha más larga"),
              (DIAS[por_dia.most_common(1)[0][0]].capitalize() if por_dia else "-", "día más productivo")]
    cw = (W - 64) / 4
    for i, (n, etiqueta) in enumerate(cifras):
        p.append(txt(32 + i * cw, 300, n, C["fg"], 32, 800, 'letter-spacing="-1"'))
        p.append(txt(32 + i * cw, 324, etiqueta, C["sub"], 13))
    y = 372
    p.append(f'<line x1="32" x2="{W - 32}" y1="{y - 18}" y2="{y - 18}" stroke="{C["linea"]}"/>')
    p.append(txt(32, y + 6, "Lenguajes más escuchados", C["fg"], 15, 700))
    total = sum(b for _, b in d["lenguajes"]) or 1
    top = d["lenguajes"][:5]
    col_w = (W - 64) / 5
    for i, (lang, b) in enumerate(top):
        x = 32 + i * col_w
        p.append(txt(x, y + 40, lang, C["fg"], 14, 600))
        p.append(f'<rect x="{x}" y="{y + 52}" width="{col_w - 24:.1f}" height="4" rx="2" fill="{C["elev"]}"/>')
        p.append(f'<rect x="{x}" y="{y + 52}" width="{(col_w - 24) * b / top[0][1]:.1f}" height="4" rx="2" '
                 f'fill="{COLORES_LENGUAJE.get(lang, C["verde"])}"/>')
        p.append(txt(x, y + 76, f"{b * 100 / total:.0f} % del código", C["sub"], 12))
    defs = (f'<radialGradient id="rs" cx=".9" cy="0" r=".9"><stop offset="0" stop-color="{C["verde"]}" stop-opacity=".18"/>'
            f'<stop offset="1" stop-color="{C["verde"]}" stop-opacity="0"/></radialGradient>')
    return svg(W, H, "".join(p), f"Tu año en GitHub: {d['commits_anio']} commits y {d['contribuciones']} contribuciones",
               defs=defs)


def svg_barra(pista, commits):
    W, H = 880, 84
    titulo, icono, colores = pista[1], pista[4], pista[5]
    p = [f'<rect width="{W}" height="{H}" rx="12" fill="#000"/>',
         portada(16, 16, 52, icono, colores, "bar", 4),
         txt(82, 38, titulo, C["fg"], 14.5, 600),
         txt(82, 58, "Matthew Garay", C["sub"], 12.5)]
    cx = W / 2 + 40
    p.append(f'<g fill="none" stroke="{C["sub"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
             f'<path d="M{cx - 96} 22h5l12 12h7M{cx - 96} 34h5l12-12h7M{cx - 76} 18l4 4-4 4M{cx - 76} 30l4 4-4 4"/>'
             f'<path d="M{cx - 44} 21v14M{cx - 30} 21l-11 7 11 7z" fill="{C["sub"]}"/>'
             f'<path d="M{cx + 44} 21v14M{cx + 30} 21l11 7-11 7z" fill="{C["sub"]}"/>'
             f'<path d="M{cx + 74} 26v-2a4 4 0 0 1 4-4h14l-3-3M{cx + 96} 30v2a4 4 0 0 1-4 4H{cx + 78}l3 3"/></g>')
    p.append(f'<circle cx="{cx}" cy="28" r="16" fill="#fff"/><path d="M{cx - 5} 21v14M{cx + 5} 21v14" '
             f'stroke="#000" stroke-width="3.2" stroke-linecap="round"/>')
    bx, bw = cx - 180, 360
    p.append(txt(bx - 10, 64, "commit 1", C["sub"], 11, extra='text-anchor="end"'))
    p.append(f'<rect x="{bx}" y="58" width="{bw}" height="4" rx="2" fill="#4D4D4D"/>')
    p.append(f'<rect class="av" x="{bx}" y="58" width="{bw}" height="4" rx="2" fill="#fff"/>')
    p.append(txt(bx + bw + 10, 64, f"commit {commits}", C["sub"], 11))
    estilo = (".av{transform-box:fill-box;transform-origin:left center;animation:av 60s linear infinite}"
              "@keyframes av{from{transform:scaleX(.03)}to{transform:scaleX(1)}}"
              "@media (prefers-reduced-motion:reduce){.av{animation:none;transform:scaleX(.4)}}")
    return svg(W, H, "".join(p), f"Reproduciendo: {titulo}", estilo)


# ================================================================ README
def tabla_populares(repos):
    filas = []
    for i, (repo, titulo, desc, stack, _, _, demo) in enumerate(PISTAS, 1):
        commits = repos.get(repo, {}).get("_commits", 0)
        num = '<img src="assets/sonando.svg" width="16" alt="Sonando">' if i == 1 else str(i)
        extra = f' · <a href="{demo}">demo</a>' if demo else ""
        filas.append(f'<tr><td align="center">{num}</td>'
                     f'<td><img src="assets/portada-{i}.svg" width="44" alt=""></td>'
                     f'<td><a href="{GH}/{repo}"><b>{escape(titulo)}</b></a>{extra}<br><sub>{escape(desc)}</sub></td>'
                     f'<td><sub>{escape(stack)}</sub></td><td align="right">{commits}</td></tr>')
    return ('<table>\n<tr><th>#</th><th></th><th align="left">Título</th><th align="left">Stack</th>'
            '<th align="right">Commits</th></tr>\n' + "\n".join(filas) + "\n</table>")


def tabla_discografia():
    celdas = []
    for i, (titulo, _, _, repo, canciones) in enumerate(ALBUMES, 1):
        lista = "".join(f"<li>{escape(c)}</li>" for c in canciones)
        celdas.append(f'<td width="33%" valign="top"><a href="{GH}/{repo}"><img src="assets/album-{i}.svg" '
                      f'width="100%" alt="Álbum {escape(titulo)}"></a><br><b>{escape(titulo)}</b><br>'
                      f'<sub>Álbum • {len(canciones)} canciones</sub>'
                      f'<details><summary><sub>Ver canciones</sub></summary><ol>{lista}</ol></details></td>')
    return "<table>\n<tr>" + "".join(celdas[:3]) + "</tr>\n<tr>" + "".join(celdas[3:]) + "</tr>\n</table>"


def readme(d, lanz):
    repos = d["repos"]
    lanzamiento = ""
    if lanz:
        lanzamiento = (f'## Nuevo lanzamiento\n\n<a href="{lanz[2]["url"]}"><img src="assets/lanzamiento.svg" '
                       f'width="100%" alt="Nuevo lanzamiento: {escape(datos_portada(lanz[1])[0])} '
                       f'{lanz[2]["tagName"]}"></a>\n\n')
    letra_url = f"{GH}/{LETRA_REPO}/blob/master/{LETRA_ARCHIVO}#{LETRA_LINEAS}"
    contacto = ["[LinkedIn](https://www.linkedin.com/in/matthewgarayperez/)"]
    if CORREO:
        contacto.append(f"[Correo](mailto:{CORREO})")
    contacto.append(f"[Todos los repositorios]({GH}?tab=repositories)")

    return f"""<!-- Generado por scripts/generar.py: edita el script, no este archivo. -->
<a href="{GH}?tab=repositories"><img src="assets/cabecera.svg" width="100%" alt="Matthew Garay: soporte de TI y desarrollo de software"></a>
<a href="{GH}?tab=repositories"><img src="assets/controles.svg" width="100%" alt="Reproducir: ver todos los repositorios"></a>

Estudio Ingeniería en Sistemas Computacionales en el TESCo y trabajo en soporte de TI desde 2021.
Casi todo lo que hay aquí salió de ese trabajo: cuando una tarea se repetía la convertía en un script,
y cuando el área de TI necesitó ordenar sus tickets y su inventario construí **Precision HelpDesk**.

**Ahora mismo:** llevando Precision HelpDesk de la prueba piloto a producción.

## Populares

{tabla_populares(repos)}

{lanzamiento}## Letra

<a href="{letra_url}"><img src="assets/letra.svg" width="100%" alt="Letra: fragmento real de Precision HelpDesk que bloquea la fila del inventario con SELECT FOR UPDATE"></a>

<details>
<summary><b>De qué trata esta canción</b></summary>

Dos administradores registran a la vez una entrada del mismo insumo. Sin bloqueo, los dos leen
`stock = 10`, suman 5 y escriben 15: una de las entradas se pierde.

`SELECT … FOR UPDATE` bloquea la fila dentro de la transacción. La segunda petición espera a que la
primera haga `commit` y entonces lee 15, no 10. Cada movimiento guarda el stock anterior y el nuevo,
así que cualquier cambio del inventario se puede auditar después.

```js
{LETRA_CODIGO}
```

[Ver en el repositorio]({letra_url}) · {repos.get(LETRA_REPO, {}).get("_commits", 0)} commits, con pruebas contra MySQL en CI

</details>

## Discografía

{tabla_discografia()}

## Acerca de

Diagnostico y reparo equipos, atiendo usuarios, configuro impresoras y reviso redes locales. De ahí
salieron [MG Toolkit]({GH}/MG-Toolkit) para el mantenimiento de Windows,
[Office Installer]({GH}/Microsoft-Office-Installer) para instalar Office con un comando y
[WeftScan]({GH}/WeftScan) para saber qué hay conectado a una red y qué puertos tiene abiertos.

En el desarrollo me interesa lo que pasa cuando varias personas usan el mismo sistema a la vez:
transacciones, bloqueos, tiempo real y permisos. Precision HelpDesk es donde más lo he trabajado.

## Créditos

**Uso a diario**<br>
JavaScript, React, Node.js, Express, MySQL, PowerShell, Python, Git

**En mis proyectos**<br>
TypeScript, Socket.IO, Tailwind CSS, Vite, PHP, Batch, Docker, Rust, Flutter

**En la universidad**<br>
Java, C, R, Prolog, SQL Server

**Infraestructura y redes**<br>
Windows, Windows Server, Linux, Cisco Packet Tracer, VLAN, subneteo VLSM

<img src="assets/resumen.svg" width="100%" alt="Tu año en GitHub: {d['commits_anio']} commits y {d['contribuciones']} contribuciones">

## Contacto

{" · ".join(contacto)}

<a href="{GH}/{PISTAS[0][0]}"><img src="assets/barra.svg" width="100%" alt="Reproduciendo: {PISTAS[0][1]}"></a>
"""


# ================================================================ main
def main():
    d = cargar_datos()
    repos = d["repos"]
    faltan = sorted(({p[0] for p in PISTAS} | {a[3] for a in ALBUMES}) - set(repos))
    if faltan:
        raise SystemExit(f"Repos inexistentes o privados en PISTAS/ALBUMES: {faltan}")

    SALIDA.mkdir(exist_ok=True)
    for viejo in SALIDA.glob("*.svg"):
        viejo.unlink()

    def guardar(nombre, contenido):
        (SALIDA / nombre).write_text(contenido, encoding="utf-8")

    guardar("cabecera.svg", svg_cabecera(d))
    guardar("controles.svg", svg_controles())
    guardar("sonando.svg", svg_sonando())
    for i, pista in enumerate(PISTAS, 1):
        guardar(f"portada-{i}.svg", svg_portada_proyecto(pista, f"p{i}"))
    candidatos = [(r["_release"]["publishedAt"], n, r["_release"]) for n, r in repos.items()
                  if r.get("_release") and r["_release"].get("publishedAt")]
    lanz = max(candidatos) if candidatos else None
    if lanz:
        guardar("lanzamiento.svg", svg_lanzamiento(lanz[1], lanz[2]))
    guardar("letra.svg", svg_letra())
    for i, (titulo, icono, colores, _, _) in enumerate(ALBUMES, 1):
        guardar(f"album-{i}.svg", svg_album(i, titulo, icono, colores))
    guardar("resumen.svg", svg_resumen(d))
    guardar("barra.svg", svg_barra(PISTAS[0], repos[PISTAS[0][0]]["_commits"]))
    (RAIZ / "README.md").write_text(readme(d, lanz), encoding="utf-8")
    print("listo:", d["commits_anio"], "commits,", d["contribuciones"], "contribuciones,",
          len(repos), "repos; lanzamiento:", lanz[1] if lanz else "ninguno")


if __name__ == "__main__":
    main()
