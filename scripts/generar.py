"""Genera el perfil de GitHub con estilo de app de música y datos reales de la API.

Uso:    GITHUB_TOKEN=... python scripts/generar.py
Salida: README.md y la carpeta assets/

Piezas, de arriba abajo (se apilan y forman una sola ventana):
  encabezado.svg   barra superior y página de artista
  populares.svg    título y columnas de la lista
  pista-NN.svg     una fila por proyecto destacado, con enlace a su repositorio
  proyectos.svg    título de la cuadrícula; tarjeta-NN.svg, una portada por cada otro proyecto
  accion-NN.svg    botón del proyecto: probar, descargar, ver la página o el código
  lanzamientos.svg título; lanzamiento-N.svg, las últimas versiones publicadas
  discografia.svg  un álbum por área de trabajo
  letra.svg        biografía en karaoke
  creditos.svg     stack y tecnologías
  resumen.svg      el año en GitHub
  contacto.svg     título; contacto-*.svg, una fila con enlace por medio
  barra.svg        reproductor
"""
import json
import os
import time
import urllib.error
import urllib.request
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from html import escape
from pathlib import Path

import portadas
from lienzo import (ANCHO, BLANCO, ELEVADO, GRIS, MARGEN, NEGRO, PANEL, REALCE, VERDE, Lienzo, envolver, medir, recortar)

USUARIO = "Matthew-Garay"
RAIZ = Path(__file__).resolve().parent.parent
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")

MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

# ================================================================ EDITA AQUÍ
NOMBRE = "Matthew Garay"
TITULAR = "Ingeniero en Sistemas Computacionales"
WEB = "https://matthewgaray.dev"

# Repositorio, título, descripción, área, tecnologías, portada (función de portadas.py) y botón (texto y enlace).
# Las primeras DESTACADAS salen en Populares y las demás en la cuadrícula. La primera suena en el reproductor.
DESTACADAS = 5
REPO = f"https://github.com/{USUARIO}/"
PAGINA = f"https://{USUARIO.lower()}.github.io/"
PISTAS = [
    ("supportly", "Supportly", "Ve y controla otra PC con un código y una contraseña. Cifrado y sin cuentas.",
     "Soporte técnico", "Tauri, Rust, WebRTC", portadas.supportly, ("Descargar", PAGINA + "supportly/")),
    ("rutas-cdmx", "Rutas CDMX", "Planea viajes en Metro, Metrobús, Cablebús y más, sin conexión. Android e iOS.",
     "Programación", "React Native, TypeScript, SQLite", portadas.rutas, ("Código", REPO + "rutas-cdmx")),
    ("WeftScan", "WeftScan", "Encuentra cada equipo de la red, revisa sus puertos y avisa si entra un desconocido.",
     "Redes", "Python, Scapy, Windows", portadas.weftscan, ("Descargar", REPO + "WeftScan/releases/latest")),
    ("simulador-terminal", "Simulador de terminal", "Practica CMD, PowerShell y Linux con 45 retos y averías, sin tocar tu equipo.",
     "Soporte técnico", "JavaScript, Node.js", portadas.simulador, ("Probar", PAGINA + "simulador-terminal/")),
    ("Microsoft-Office-Installer", "Office Installer", "Instala Office LTSC 2024, 2021, 2019 o 2016 con un solo comando.",
     "Soporte técnico", "PowerShell, Windows Forms", portadas.office, ("Página", PAGINA + "Microsoft-Office-Installer/")),
    ("SIDE-B", "SIDE-B", "Lo que suena en Windows, en un disco 3D con letra en karaoke.",
     "Programación", "Python, Three.js", portadas.side_b, ("Descargar", REPO + "SIDE-B/releases/latest")),
    ("Portfolio-Matthew-Garay", "Matthew Garay OS", "Mi portafolio con forma de escritorio: ventanas, terminal y juegos.",
     "Programación", "JavaScript, CSS", portadas.matthew_os, ("Probar", WEB)),
    ("MG-Toolkit", "MG Toolkit", "Limpieza, reparación y diagnóstico de Windows en un solo archivo.",
     "Mantenimiento", "Batch, PowerShell", portadas.toolkit, ("Descargar", REPO + "MG-Toolkit/releases/latest")),
    ("qr-studio", "QR Studio", "Códigos QR con logo y colores, en PNG, SVG, PDF y EPS.",
     "Programación", "JavaScript, PWA", portadas.qr, ("Probar", PAGINA + "qr-studio/")),
    ("price-signal", "Price Signal", "Avisa cuando baja un precio, con extensión de Chrome y bot.",
     "Programación", "JavaScript, Python", portadas.precio, ("Página", PAGINA + "price-signal/")),
    ("price-desk", "Price Desk", "Elige un precio con un clic en la tienda y te avisa cuando cambia.",
     "Programación", "JavaScript, Chrome", portadas.precio_clic, ("Código", REPO + "price-desk")),
    ("museo-3d", "Museo 3D", "Dos salas con 25 obras maestras a tamaño real, en el navegador.",
     "Programación", "Three.js, WebGL", portadas.museo, ("Probar", PAGINA + "museo-3d/")),
    ("Adobe-Genuine-Service-AGS-Alert", "Adobe AGS Alert", "Desactiva Adobe Genuine Service y lo mantiene desactivado.",
     "Mantenimiento", "PowerShell", portadas.ags, ("Código", REPO + "Adobe-Genuine-Service-AGS-Alert")),
]

LETRA = [
    "Perfil híbrido en TI: combino el desarrollo de software y las soluciones web con el soporte técnico.",
    "Manejo bases de datos para el análisis y el mantenimiento de hardware y software.",
    "Me distingo por un enfoque resolutivo y paciente: busco la causa raíz de cada problema y dejo la solución documentada.",
]

ALBUMES = [
    ("Mantenimiento y reparación", portadas.mantenimiento, [
        "Diagnóstico de fallas de hardware y software",
        "Limpieza interna y mantenimiento preventivo",
        "Cambio de componentes: RAM, SSD y discos",
        "Formateo, respaldo y recuperación de datos",
        "Optimización y reparación de Windows",
    ]),
    ("Soporte técnico", portadas.soporte, [
        "Mesa de ayuda y atención a usuarios",
        "Instalación de Windows, Office y controladores",
        "Impresoras láser y térmicas",
        "Redes LAN: cableado, VLAN y subneteo VLSM",
        "Despliegue automatizado con PowerShell",
    ]),
    ("Programación", portadas.programacion, [
        "Aplicaciones web con React, Vite y Tailwind",
        "APIs REST con Node.js y Express",
        "Autenticación JWT y permisos por rol",
        "Tiempo real con Socket.IO y WebSockets",
        "Aplicaciones de escritorio en Python",
    ]),
    ("Bases de datos", portadas.bases, [
        "Modelado entidad-relación",
        "Normalización hasta tercera forma normal",
        "MySQL y SQL Server",
        "Transacciones y control de concurrencia",
        "Reportes y análisis con Power BI",
    ]),
    ("Redes", portadas.redes, [
        "Cableado estructurado",
        "Segmentación con VLAN",
        "Subneteo VLSM",
        "Topologías en Cisco Packet Tracer",
        "Diagnóstico de conectividad",
    ]),
    ("Seguridad", portadas.seguridad, [
        "Escaneo de puertos y hosts",
        "Cifrado RSA y Diffie-Hellman",
        "Control de acceso por rol",
        "Respaldos automatizados",
        "Parches y servicios innecesarios",
    ]),
]

CREDITOS = [
    ("Backend y bases de datos", "Node.js, Express, PHP, Python, Java, C, C#, MySQL, SQL Server"),
    ("Frontend y UI", "React, TypeScript, JavaScript, Tailwind CSS, Vite, HTML/CSS, Bootstrap, Flutter"),
    ("Infraestructura y soporte TI", "Windows, Windows Server, Linux, PowerShell, Batch, TeamViewer, AWS, Cisco Packet Tracer"),
    ("Herramientas", "Git, GitHub, VS Code, Visual Studio, Postman, Power BI, Excel"),
]

CONTACTO = [
    ("web", "Página web", "matthewgaray.dev", WEB),
    ("correo", "Correo", "1911.garay.perez@gmail.com", "mailto:1911.garay.perez@gmail.com"),
    ("linkedin", "LinkedIn", "linkedin.com/in/matthewgarayperez", "https://linkedin.com/in/matthewgarayperez"),
]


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
            latestRelease{tagName publishedAt url}}}""",
                    o=USUARIO, n=nombre)["repository"]
        ref = d["defaultBranchRef"]
        nombres[nombre]["_commits"] = ref["target"]["history"]["totalCount"] if ref else 0
        lanzamiento = d["latestRelease"] or {}
        # las etiquetas que no son versiones (datos-…) no se muestran
        if lanzamiento.get("tagName", "").startswith("v"):
            nombres[nombre].update(_version=lanzamiento["tagName"], _lanzado=lanzamiento["publishedAt"], _url=lanzamiento["url"])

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
        "hoy": date.today(),
    }


# ================================================================ iconos (caja de 16 × 16)
PLAY = "M3 1.7a.7.7 0 0 1 1.05-.6l10.9 6.3a.7.7 0 0 1 0 1.2L4.05 14.9A.7.7 0 0 1 3 14.3z"
PAUSA = "M2.7 1a.7.7 0 0 0-.7.7v12.6c0 .4.3.7.7.7h2.6a.7.7 0 0 0 .7-.7V1.7A.7.7 0 0 0 5.3 1zm8 0a.7.7 0 0 0-.7.7v12.6c0 .4.3.7.7.7h2.6a.7.7 0 0 0 .7-.7V1.7a.7.7 0 0 0-.7-.7z"
ANTERIOR = "M3.3 1a.7.7 0 0 1 .7.7v5.2L12.95 1.7A.7.7 0 0 1 14 2.3v11.4a.7.7 0 0 1-1.05.6L4 9.1v5.2a.7.7 0 0 1-1.4 0V1.7a.7.7 0 0 1 .7-.7z"
SIGUIENTE = "M12.7 1a.7.7 0 0 0-.7.7v5.2L3.05 1.7A.7.7 0 0 0 2 2.3v11.4a.7.7 0 0 0 1.05.6L12 9.1v5.2a.7.7 0 0 0 1.4 0V1.7a.7.7 0 0 0-.7-.7z"
ALEATORIO = "M1 4h2.6c1.2 0 2 .6 2.7 1.6l3.4 4.8c.7 1 1.5 1.6 2.7 1.6H15M1 12h2.6c1.2 0 2-.6 2.7-1.6l.7-1M9 6.6l.7-1C10.4 4.6 11.2 4 12.4 4H15M12.8 1.8L15 4l-2.2 2.2M12.8 9.8L15 12l-2.2 2.2"
REPETIR = "M1 8V6.5A2.5 2.5 0 0 1 3.5 4H12.5M10.3 1.8L12.5 4l-2.2 2.2M15 8v1.5a2.5 2.5 0 0 1-2.5 2.5H3.5M5.7 14.2L3.5 12l2.2-2.2"
LUPA = "M7 12.2A5.2 5.2 0 1 0 7 1.8a5.2 5.2 0 0 0 0 10.4zM10.8 10.8L14.5 14.5"
CASA = "M2 6.8L8 2l6 4.8V14H10V9.5H6V14H2z"
CAMPANA = "M8 1.8a4.3 4.3 0 0 0-4.3 4.3v3.2L2.2 12h11.6l-1.5-2.7V6.1A4.3 4.3 0 0 0 8 1.8zM6.4 14.2h3.2"
AMIGOS = "M6 7.5A2.7 2.7 0 1 0 6 2.1a2.7 2.7 0 0 0 0 5.4zM1.2 13.8c0-2.6 2-4.3 4.8-4.3s4.8 1.7 4.8 4.3zM10.8 2.4a2.7 2.7 0 0 1 0 4.9M12.3 9.9c1.5.6 2.5 1.9 2.5 3.9"
EXPLORAR = "M2 6.5h12M3.3 6.5l.9 7.5h7.6l.9-7.5M4.2 4h7.6M5.4 1.7h5.2"
SALIR = "M6 3H3v10h10v-3M9 2.5h4.5V7M13.5 2.5L7.5 8.5"
BAJAR = "M8 1.8v8.4M4.5 7L8 10.5 11.5 7M2.5 14h11"
CODIGO = "M5.3 4L1.5 8l3.8 4M10.7 4l3.8 4-3.8 4"
ATRAS = "M10.5 2L4.5 8l6 6"
ADELANTE = "M5.5 2l6 6-6 6"
PALOMA = "M4.7 8.3l2.3 2.3 4.4-4.8"
LETRAS = "M10.7 1.6a3.3 3.3 0 0 1 3.7 5.3 3.3 3.3 0 0 1-4.7.2L3.2 13.6 2 12.4 8.7 6a3.3 3.3 0 0 1 2-4.4z"
COLA = "M1.5 3.2h13v3.6h-13zM1.5 10h13M1.5 13.3h13"
PANTALLA = "M1.5 3h13v8h-13zM5 14h6"
VOLUMEN = "M1.5 6v4h2.3L8 13V3L3.8 6zM10.7 5.6a3.2 3.2 0 0 1 0 4.8M12.7 3.6a6 6 0 0 1 0 8.8"


def miles(n):
    return f"{n:,}"


def fecha_local(iso):
    """Día en la Ciudad de México (UTC-6, sin horario de verano)."""
    return datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(timezone(timedelta(hours=-6))).date()


def fecha_corta(d):
    return f"{d.day} {MESES[d.month - 1]} {d.year}"


def boton_play(l, cx, cy, r, color=VERDE, icono=PLAY):
    l.circulo(cx, cy, r, color)
    t = r * .86
    l.trazo(cx - t / 2 + (r * .04 if icono is PLAY else 0), cy - t / 2, icono, NEGRO, tam=t)


def ecualizador(l, x, y, alto=14):
    l.estilos.append(".e{transform-box:fill-box;transform-origin:bottom;animation:e 1s ease-in-out infinite alternate}"
                     "@keyframes e{0%{transform:scaleY(.25)}40%{transform:scaleY(.9)}70%{transform:scaleY(.45)}to{transform:scaleY(1)}}"
                     "@media(prefers-reduced-motion:reduce){.e{animation:none}}")
    for i, demora in enumerate((0, -.7, -.35, -.9)):
        l.rect(x + i * 4, y, 2.6, alto, VERDE, extra=f'class="e" style="animation-delay:{demora}s"')


# ================================================================ piezas
def encabezado(d):
    l = Lienzo(494, f"{NOMBRE}, {TITULAR}. {miles(d['contribuciones'])} contribuciones en el último año.", arriba=True)
    l.rect(0, 12, ANCHO, 52, NEGRO)
    l.rect(MARGEN, 0, ANCHO - 2 * MARGEN, 20, NEGRO)
    # barra superior
    for i in range(3):
        l.circulo(28 + i * 7, 32, 2, GRIS)
    l.trazo(70, 23, ATRAS, GRIS, tam=18, relleno=False)
    l.trazo(104, 23, ADELANTE, "#6A6A6A", tam=18, relleno=False)
    l.circulo(238, 32, 22, ELEVADO)
    l.trazo(227, 21, CASA, BLANCO, tam=22)
    l.rect(268, 10, 372, 44, ELEVADO, 22)
    l.trazo(282, 22, LUPA, GRIS, tam=20, relleno=False)
    l.txt(312, 37.5, "¿Qué quieres reproducir?", 15, 400, GRIS)
    l.rect(590, 20, 1, 24, "#7C7C7C")
    l.trazo(604, 22, EXPLORAR, GRIS, tam=20, relleno=False)
    l.trazo(742, 23, CAMPANA, GRIS, tam=18, relleno=False)
    l.trazo(780, 23, AMIGOS, GRIS, tam=18, relleno=False)
    l.circulo(838, 32, 25, ELEVADO)
    l.circulo(838, 32, 20, BLANCO)
    l.add(portadas.logo(821, 15, 34, None))

    # portada del artista: el logo como monumento en el atardecer del portafolio
    y0, yh = 64, 318
    corte = l.recorte(MARGEN, y0, ANCHO - 2 * MARGEN, 440, 8)
    cielo = l.degradado((0, "#2A1638", 1), (.45, "#7A2C55", 1), (.8, "#E2683C", 1), (1, "#F2A65A", 1))
    sombra = l.degradado((0, "#000", 0), (.5, "#000", .06), (1, "#000", .34))
    tinte = l.degradado((0, "#4E1E2E", 1), (1, PANEL, 1))
    l.add(f'<g {corte}><rect x="0" y="{y0}" width="880" height="{yh}" fill="{cielo}"/>'
          f'<circle cx="746" cy="222" r="92" fill="#FFD08A" fill-opacity=".9"/>'
          f'<path d="M0 300q150-54 330-14t300-22 250 4v130H0z" fill="#A8433F"/>'
          + portadas.logo(614, 84, 264, None, "#FFF", "#FFF")
          + f'<path d="M0 330q200-60 420-16t460-34v110H0z" fill="#6B2A3C"/>'
          f'<path d="M0 362q240-44 470-10t410-24v60H0z" fill="#3A1522"/>'
          f'<rect x="0" y="{y0}" width="880" height="{yh}" fill="{sombra}"/>'
          f'<rect x="0" y="{y0 + yh}" width="880" height="112" fill="{tinte}"/></g>')
    l.txt(32, 246, TITULAR, 17, 600)
    l.txt(29, 322, NOMBRE, 82, 900, espaciado=-3)
    l.txt(32, 360, f"{miles(d['contribuciones'])} contribuciones en el último año", 17, 500)

    # acciones
    cy = 438
    boton_play(l, 60, cy, 28)
    l.trazo(112, cy - 15, ALEATORIO, VERDE, tam=30, relleno=False, grosor=1.3)
    l.circulo(127, cy + 23, 2, VERDE)
    l.rect(168.5, cy - 16.5, 84, 33, "none", 16.5, 'stroke="#7C7C7C"')
    l.txt(210.5, cy + 5, "Seguir", 14, 700, ancla="centro")
    for i in range(3):
        l.circulo(282 + i * 8, cy, 2.3, GRIS)
    return l


# columnas de la lista; el botón va en su propia pieza, a partir de CORTE
COL = {"num": 44, "img": 58, "titulo": 152, "area": 438, "fecha": 554, "fin": 694}
CORTE = 704  # 80 %
# GitHub reserva un renglón de 21 px por imagen en el teléfono: una fila más baja dejaría una raya entre piezas.
FILA = 68
ALTO_PISTA = 112


def lineas_justas(texto, tam, ancho, maximo):
    lineas = envolver(texto, tam, 400, ancho)
    if len(lineas) > maximo:
        raise ValueError(f"La descripción ocupa más de {maximo} líneas: {texto!r}")
    return lineas


def etiquetas(l, x, y, tecnologias, color):
    for t in tecnologias.split(", "):
        w = medir(t, 11.5, 600) + 16
        l.rect(x, y, w, 20, color, 10)
        l.txt(x + w / 2, y + 14, t, 11.5, 600, "#DEDEDE", "centro")
        x += w + 5


def boton(l, x, cy, texto, ancla="izq"):
    """Botón de un proyecto. Verde si se puede usar en el navegador; los demás, con borde."""
    icono, lleno = {"Probar": (PLAY, True), "Descargar": (BAJAR, False), "Página": (SALIR, False), "Código": (CODIGO, False)}[texto]
    w = medir(texto, 13.5, 700) + 46
    x = x - w if ancla == "der" else x
    color = NEGRO if texto == "Probar" else BLANCO
    l.rect(x + .5, cy - 15.5, w - 1, 31, VERDE if texto == "Probar" else "none", 15.5, "" if texto == "Probar" else 'stroke="#7C7C7C"')
    l.trazo(x + 14, cy - 6.5, icono, color, tam=13, relleno=lleno, grosor=1.8)
    l.txt(x + 32, cy + 5, texto, 13.5, 700, color)


def titulo_seccion(texto, etiqueta, alto=FILA, tramo=(0, ANCHO)):
    l = Lienzo(alto, etiqueta, tramo=tramo)
    l.txt(32, alto - 24, texto, 24, 700, espaciado=-.4)
    return l


def populares():
    l = Lienzo(92, "Populares: proyectos destacados")
    l.txt(32, 34, "Populares", 24, 700, espaciado=-.4)
    y = 72
    l.txt(COL["num"], y, "#", 14, 400, GRIS, "der")
    for clave, t in (("img", "Título"), ("area", "Álbum"), ("fecha", "Actualizado")):
        l.txt(COL[clave], y, t, 14, 400, GRIS)
    l.txt(COL["fin"], y, "Commits", 14, 400, GRIS, "der")
    l.rect(24, 84, ANCHO - 48, 1, REALCE)
    return l


def pista(i, datos, repo):
    """Fila de Populares: devuelve la pieza del repositorio y la del botón."""
    _, titulo, desc, area, tecnologias, dibujo, (accion, _) = datos
    l = Lienzo(ALTO_PISTA, f"{i}. {titulo}: {desc} {tecnologias}", tramo=(0, CORTE))
    b = Lienzo(ALTO_PISTA, f"{accion}: {titulo}", tramo=(CORTE, ANCHO))
    suena = i == 1
    if suena:
        for pieza in (l, b):
            pieza.rect(16, 2, ANCHO - 32, ALTO_PISTA - 4, REALCE, 6)
        ecualizador(l, 29, 48)
    else:
        l.txt(COL["num"], 61, i, 16, 400, GRIS, "der")
    portadas.poner(l, dibujo, COL["img"], 16, 80)
    x = l.txt(COL["titulo"], 30, titulo, 18, 600, VERDE if suena else BLANCO)
    version = repo.get("_version")
    if version:
        w = medir(version, 11, 600) + 14
        l.rect(x + 8.5, 15.5, w, 18, "none", 9, 'stroke="#7C7C7C"')
        l.txt(x + 8.5 + w / 2, 28.3, version, 11, 600, GRIS, "centro")
    for j, linea in enumerate(lineas_justas(desc, 14, COL["area"] - 12 - COL["titulo"], 2)):
        l.txt(COL["titulo"], 50 + j * 18, linea, 14, 400, GRIS)
    etiquetas(l, COL["titulo"], 78, tecnologias, "#404040" if suena else REALCE)
    l.txt(COL["area"], 61, area, 14.5, 400, GRIS)
    if repo.get("pushed_at"):
        l.txt(COL["fecha"], 61, fecha_corta(fecha_local(repo["pushed_at"])), 14.5, 400, GRIS)
    l.txt(COL["fin"], 61, miles(repo.get("_commits", 0)), 14.5, 400, GRIS, "der")
    boton(b, 848, 56, accion, "der")
    return l, b


def columna(i, columnas, w):
    """Columna i de una fila con contenido de ancho w. Devuelve el tramo y la x del contenido.

    Los tramos son iguales: con anchos distintos, el navegador redondea distinto la altura y deja una raya entre filas.
    """
    return (i * ANCHO / columnas, (i + 1) * ANCHO / columnas), 32 + i * (ANCHO - 64 - w) / (columnas - 1)


def tarjeta(i, datos, repo):
    """Portada de la cuadrícula: devuelve la pieza del repositorio y la del botón."""
    _, titulo, desc, area, tecnologias, dibujo, (accion, _) = datos
    w = 188
    tramo, x = columna(i % 4, 4, w)
    l = Lienzo(360, f"{titulo}: {desc} {tecnologias}", tramo=tramo)
    b = Lienzo(FILA, f"{accion}: {titulo}", tramo=tramo)
    portadas.poner(l, dibujo, x, 4, w, 6)
    l.txt(x, 224, titulo, 17, 700)
    l.txt(x, 244, " • ".join(t for t in (repo.get("_version"), area) if t), 13.5, 400, GRIS)
    for j, linea in enumerate(lineas_justas(desc, 13.5, w, 3)):
        l.txt(x, 267 + j * 18, linea, 13.5, 400, "#DEDEDE")
    etiquetas(l, x, 316, tecnologias, REALCE)
    if repo.get("pushed_at"):
        l.txt(x, 355, f"{fecha_corta(fecha_local(repo['pushed_at']))} • {miles(repo.get('_commits', 0))} commits", 12.5, 400, GRIS)
    boton(b, x, 26, accion)
    return l, b


def ver_todos():
    l = Lienzo(FILA, "Ver todos los repositorios", tramo=(CORTE, ANCHO))
    l.txt(ANCHO - 32, FILA - 25, "Ver todos", 14, 700, GRIS, "der")
    return l


def ultimos_lanzamientos(repos):
    """Las seis versiones más recientes: (pista, repositorio)."""
    con_version = [(p, repos[p[0]]) for p in PISTAS if repos.get(p[0], {}).get("_lanzado")]
    return sorted(con_version, key=lambda c: c[1]["_lanzado"], reverse=True)[:6]


def lanzamiento(i, datos, repo):
    _, titulo, _, _, _, dibujo, _ = datos
    version, dia = repo["_version"], fecha_corta(fecha_local(repo["_lanzado"]))
    w = 260
    tramo, x = columna(i % 3, 3, w)
    l = Lienzo(76, f"{titulo} {version}, {dia}", tramo=tramo)
    l.rect(x, 4, w, 64, REALCE, 6)
    portadas.poner(l, dibujo, x, 4, 64, 6)
    l.txt(x + 78, 32, titulo, 15.5, 700)
    l.txt(x + 78, 52, f"{version} • {dia}", 13.5, 400, GRIS)
    return l


def discografia():
    alto = 314
    filas = (len(ALBUMES) + 1) // 2
    l = Lienzo(76 + filas * alto, "Discografía: " + ". ".join(f"{t}: {', '.join(p)}" for t, _, p in ALBUMES))
    l.txt(32, 54, "Discografía", 24, 700, espaciado=-.4)
    l.txt(ANCHO - 32, 53, "Mostrar todo", 14, 700, GRIS, "der")
    for i, (titulo, dibujo, temas) in enumerate(ALBUMES):
        x, y = 32 + (i % 2) * 420, 80 + (i // 2) * alto
        portadas.poner(l, dibujo, x, y, 112, 6)
        lineas = envolver(titulo, 24, 800, 260)
        yt = y + (52 if len(lineas) == 1 else 34)
        for j, linea in enumerate(lineas):
            l.txt(x + 128, yt + j * 27, linea, 24, 800, espaciado=-.5)
        l.txt(x + 128, yt + len(lineas) * 27, f"Álbum • 2026 • {len(temas)} canciones", 14, 400, GRIS)
        for j, tema in enumerate(temas):
            yf = y + 142 + j * 30
            l.txt(x + 16, yf, j + 1, 14.5, 400, GRIS, "der")
            l.txt(x + 34, yf, recortar(tema, 15, 500, 350), 15, 500)
    return l


def letra():
    tam, salto = 30, 41
    lineas = [(k, t) for k, frase in enumerate(LETRA) for t in envolver(frase, tam, 800, ANCHO - 112)]
    alto = 96 + (len(lineas) - 1) * salto + (len(LETRA) - 1) * 14 + 40
    l = Lienzo(alto + 16, "Acerca de mí. " + " ".join(LETRA))
    l.rect(24, 0, ANCHO - 48, alto, "#2D6DB2", 8)
    l.txt(52, 42, "Letra", 17, 700)
    l.circulo(824, 36, 16, NEGRO, 'fill-opacity=".3"')
    l.trazo(816, 28, LETRAS, BLANCO)
    y, paso, total = 96, 2.4, 2.4 * (len(lineas) + 3)
    for i, (k, t) in enumerate(lineas):
        ini = i * paso / total * 100
        l.estilos.append(f".l{i}{{animation:l{i} {total:g}s linear infinite}}@keyframes l{i}{{0%,{ini:.1f}%{{fill:#0B2747}}{ini + 1.5:.1f}%,98%{{fill:#FFF}}to{{fill:#0B2747}}}}"
                         if i else ".l0{fill:#FFF}")
        l.txt(52, y + i * salto + k * 14, t, tam, 800, espaciado=-.5, clase=f"l{i}")
    l.estilos.append("@media(prefers-reduced-motion:reduce){g{animation:none!important}}")
    return l


def creditos():
    tecs = json.loads((Path(__file__).parent / "tecnologias.json").read_text(encoding="utf-8"))
    col = (ANCHO - 64 - 32) / 2
    bloques = [(rol, envolver(t, 15, 400, col)) for rol, t in CREDITOS]
    altos = [max(len(b[1]) for b in bloques[i:i + 2]) * 21 + 48 for i in range(0, len(bloques), 2)]
    y_tec = 76 + sum(altos) + 12
    filas = -(-len(tecs) // 6)
    l = Lienzo(int(y_tec + 20 + filas * 56 + 16), "Créditos. " + ". ".join(f"{r}: {t}" for r, t in CREDITOS))
    l.txt(32, 44, "Créditos", 24, 700, espaciado=-.4)
    for i, (rol, lineas) in enumerate(bloques):
        x, y = 32 + (i % 2) * (col + 32), 84 + sum(altos[:i // 2])
        l.txt(x, y, rol, 16, 600)
        for j, linea in enumerate(lineas):
            l.txt(x, y + 23 + j * 21, linea, 15, 400, GRIS)
    w = (ANCHO - 64 - 5 * 8) / 6
    for i, t in enumerate(tecs):
        x, y = 32 + (i % 6) * (w + 8), y_tec + (i // 6) * 56
        corte = l.recorte(x, y, w, 48, 4)
        l.add(f'<g {corte}><rect x="{x:g}" y="{y:g}" width="{w:g}" height="48" fill="{REALCE}"/><rect x="{x:g}" y="{y:g}" width="44" height="48" fill="{t["color"]}"/></g>')
        lado = 24 * min(t["factor"], 1.35)
        l.trazo(x + 22 - lado / 2, y + 24 - lado / 2, t["trazo"], BLANCO, caja=24, tam=lado)
        l.txt(x + 52, y + 29, t["nombre"], min(13.5, 13.5 * (w - 60) / medir(t["nombre"], 13.5, 700)), 700)
    return l


# ================================================================ resumen del año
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


def resumen(d):
    l = Lienzo(580, f"Mi año en GitHub: {miles(d['commits_anio'])} commits, {miles(d['contribuciones'])} contribuciones")
    l.txt(32, 44, "Mi resumen del año", 24, 700, espaciado=-.4)
    y = 64
    # commits y actividad por semana
    l.rect(24, y, 512, 348, "#CDF564", 8)
    l.txt(48, y + 40, "En los últimos 12 meses hice", 19, 700, NEGRO)
    l.txt(42, y + 142, miles(d["commits_anio"]), 124, 900, NEGRO, espaciado=-6)
    l.txt(48, y + 188, "commits", 30, 900, NEGRO, espaciado=-.6)
    semanas = d["semanas"]
    maximo, base, paso = max(semanas) or 1, y + 312, 464 / len(semanas)
    for i, v in enumerate(semanas):
        h = max(3, 100 * (v / maximo) ** .6)
        l.rect(48 + i * paso, base - h, paso - 2.4, h, NEGRO, 1.5)
    anterior = None
    for i in range(0, len(semanas), 4):
        mes = d["dias"][min(i * 7, len(d["dias"]) - 1)][0].month
        if mes != anterior and 48 + i * paso < 490:
            l.txt(48 + i * paso, base + 20, MESES[mes - 1], 12.5, 600, NEGRO)
        anterior = mes
    # lenguajes
    l.rect(544, y, 312, 348, "#4100F5", 8)
    l.txt(568, y + 40, "Lenguajes más usados", 19, 700)
    total = sum(b for _, b in d["lenguajes"]) or 1
    for i, (nombre, b) in enumerate(d["lenguajes"][:5]):
        yf = y + 94 + i * 52
        l.txt(568, yf, i + 1, 34, 900, "#CDF564")
        l.txt(604, yf - 3, nombre, 25, 800, espaciado=-.5)
        l.txt(832, yf - 3, f"{b * 100 / total:.0f} %", 17, 700, "#CDF564", "der")
    # datos sueltos
    mayor, _ = rachas(d["dias"])
    por_dia = Counter()
    for f, n in d["dias"]:
        por_dia[f.weekday()] += n
    favorito = DIAS[por_dia.most_common(1)[0][0]]
    w = (ANCHO - 48 - 16) / 3
    for i, (color, rotulo, valor) in enumerate((("#FF4632", "Racha más larga", f"{mayor} días"), ("#F59BC6", "Mi día más productivo", favorito),
                                                ("#FFC864", "Contribuciones", miles(d["contribuciones"])))):
        x = 24 + i * (w + 8)
        l.rect(x, y + 356, w, 112, color, 8)
        l.txt(x + 20, y + 388, rotulo, 16, 700, NEGRO)
        l.txt(x + 18, y + 444, valor, 46, 900, NEGRO, espaciado=-1.6)
    l.txt(ANCHO - 24, 562, f"Actualizado el {fecha_corta(d['hoy'])}", 13, 400, GRIS, "der")
    return l


# ================================================================ contacto y reproductor
GMAIL_TRAZO = ("M24 5.457v13.909c0 .904-.732 1.636-1.636 1.636h-3.819V11.73L12 16.64l-6.545-4.91v9.273H1.636A1.636 "
               "1.636 0 0 1 0 19.366V5.457c0-2.023 2.309-3.178 3.927-1.964L5.455 4.64 12 9.548l6.545-4.91 1.528-1.145"
               "C21.69 2.28 24 3.434 24 5.457z")
LINKEDIN_LETRAS = ("M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046"
                   "c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 "
                   "2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452z")



def contacto_fila(clave, rotulo, valor):
    l = Lienzo(FILA, f"{rotulo}: {valor}")
    l.rect(24, 2, ANCHO - 48, 60, ELEVADO, 6)
    if clave == "web":
        l.add(portadas.logo(34, 12, 40, radio=90))
    else:
        l.rect(34, 12, 40, 40, BLANCO if clave == "correo" else "#0A66C2", 6)
        t, c = (GMAIL_TRAZO, "#EA4335") if clave == "correo" else (LINKEDIN_LETRAS, BLANCO)
        l.trazo(43, 21, t, c, caja=24, tam=22)
    l.txt(90, 29, rotulo, 16, 600)
    l.txt(90, 48, valor, 14.5, 400, GRIS)
    l.trazo(820, 23, SALIR, GRIS, tam=18, relleno=False)
    return l


def barra(repo):
    titulo, dibujo = PISTAS[0][1], PISTAS[0][5]
    l = Lienzo(88, f"Reproduciendo: {titulo}, de {NOMBRE}", abajo=True, panel=False)
    portadas.poner(l, dibujo, 16, 16, 56)
    x = max(l.txt(86, 41, titulo, 15, 600), l.txt(86, 60, NOMBRE, 12.5, 400, GRIS))
    l.circulo(x + 22, 44, 8, VERDE)
    l.trazo(x + 14, 36, PALOMA, NEGRO, relleno=False, grosor=1.8)
    cx, cy = ANCHO / 2, 32
    l.trazo(cx - 94, cy - 9, ALEATORIO, VERDE, tam=18, relleno=False)
    l.circulo(cx - 85, cy + 14, 1.8, VERDE)
    l.trazo(cx - 52, cy - 9, ANTERIOR, GRIS, tam=18)
    boton_play(l, cx, cy, 17, BLANCO, PAUSA)
    l.trazo(cx + 34, cy - 9, SIGUIENTE, GRIS, tam=18)
    l.trazo(cx + 76, cy - 9, REPETIR, GRIS, tam=18, relleno=False)
    bx, bw = cx - 150, 300
    l.rect(bx, 66, bw, 4, "#4D4D4D", 2)
    l.rect(bx, 66, bw, 4, BLANCO, 2, 'class="a"')
    l.estilos.append(".a{transform-box:fill-box;transform-origin:left;transform:scaleX(.6);animation:a 40s linear infinite}"
                     "@keyframes a{from{transform:scaleX(.02)}to{transform:scaleX(1)}}@media(prefers-reduced-motion:reduce){.a{animation:none}}")
    l.txt(bx - 10, 72, repo.get("_version") or "", 12, 400, GRIS, "der")
    l.txt(bx + bw + 10, 72, f"{repo.get('_commits', 0)} commits", 12, 400, GRIS)
    for i, (icono, color, relleno) in enumerate(((LETRAS, VERDE, True), (COLA, GRIS, False), (PANTALLA, GRIS, False), (VOLUMEN, GRIS, False))):
        l.trazo(676 + i * 29, 24, icono, color, relleno=relleno)
    l.rect(788, 30, 76, 4, "#4D4D4D", 2)
    l.rect(788, 30, 54, 4, BLANCO, 2)
    return l


# ================================================================ salida
def generar(d, raiz=RAIZ):
    """Escribe las piezas y el README en raiz. No usa la red: todo sale de d."""
    salida = raiz / "assets"
    salida.mkdir(parents=True, exist_ok=True)
    repos = d["repos"]
    piezas = [("encabezado", encabezado(d), WEB), ("populares", populares(), None)]
    for i, p in enumerate(PISTAS[:DESTACADAS], 1):
        fila, accion = pista(i, p, repos.get(p[0], {}))
        piezas += [(f"pista-{i:02d}", fila, REPO + p[0]), (f"accion-{i:02d}", accion, p[6][1])]
    piezas += [("proyectos", titulo_seccion("Más proyectos", "Más proyectos", tramo=(0, CORTE)), None),
               ("ver-todos", ver_todos(), f"https://github.com/{USUARIO}?tab=repositories")]
    resto = list(enumerate(PISTAS[DESTACADAS:], DESTACADAS + 1))
    for k in range(0, len(resto), 4):
        fila = [(i, p, tarjeta(i - DESTACADAS - 1, p, repos.get(p[0], {}))) for i, p in resto[k:k + 4]]
        piezas += [(f"tarjeta-{i:02d}", t[0], REPO + p[0]) for i, p, t in fila]
        piezas += [(f"accion-{i:02d}", t[1], p[6][1]) for i, p, t in fila]
    nuevos = ultimos_lanzamientos(repos)
    nuevos = nuevos[:len(nuevos) // 3 * 3]  # solo filas completas
    if nuevos:
        piezas.append(("lanzamientos", titulo_seccion("Últimos lanzamientos", "Últimos lanzamientos"), None))
        piezas += [(f"lanzamiento-{i + 1}", lanzamiento(i, p, r), r["_url"]) for i, (p, r) in enumerate(nuevos)]
    piezas += [("discografia", discografia(), None), ("letra", letra(), None), ("creditos", creditos(), None), ("resumen", resumen(d), None),
               ("contacto", titulo_seccion("Contacto", "Contacto"), None)]
    piezas += [(f"contacto-{c}", contacto_fila(c, r, v), url) for c, r, v, url in CONTACTO]
    piezas += [("barra", barra(repos.get(PISTAS[0][0], {})), None)]
    html = ""
    for nombre, lienzo, url in piezas:
        (salida / f"{nombre}.svg").write_text(lienzo.svg(), encoding="utf-8", newline="\n")
        x0, x1 = lienzo.tramo
        ancho = int((x1 - x0) / ANCHO * 1e6) / 1e4  # hacia abajo: si la fila pasara de 100 %, saltaría de renglón
        img = f'<img align="top" src="assets/{nombre}.svg" width="{ancho:g}%" alt="{escape(lienzo.etiqueta)}"/>'
        html += f'<a href="{url}">{img}</a>' if url else img
        html += "\n" if x1 == ANCHO else ""  # un salto entre piezas de la misma fila dejaría un hueco
    actuales = {f"{nombre}.svg" for nombre, _, _ in piezas}
    for viejo in salida.glob("*.svg"):  # el número de piezas cambia
        if viejo.name not in actuales:
            viejo.unlink()
    nota = ("<!-- Generado por scripts/generar.py: no lo edites a mano. Documentación en docs/README.es.md -->\n")
    pie = (f'\n<p align="center"><sub><a href="docs/README.es.md">Cómo está hecho este perfil</a> &nbsp;·&nbsp; <a href="docs/README.md">How this profile is made</a></sub></p>\n')
    (raiz / "README.md").write_text(nota + '<p align="center">\n' + html + "</p>\n" + pie, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    datos = cargar_datos()
    generar(datos)
    print("listo:", datos["commits_anio"], "commits,", datos["contribuciones"], "contribuciones,", len(datos["repos"]), "repos")
