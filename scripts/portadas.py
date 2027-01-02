"""Portadas de los proyectos y de los álbumes. Cada función dibuja en un cuadro de 100 × 100."""

LOGO_M = "M275 287h71l166 168 165-168h72v31L512 557 346 391v346h-71zM749 380v104h-88q9-17 23-32z"
LOGO_G = "M602 530h147v207H563A159 159 0 0 1 411 528l60 44A92 92 0 0 0 563 669h114v-73H554z"


def logo(x, y, tam, fondo="#FFF", m="#2D6DB2", g="#1F2A3D", radio=138):
    base = f'<rect x="212" y="212" width="600" height="600" rx="{radio}" fill="{fondo}"/>' if fondo else ""
    return (f'<g transform="translate({x:g} {y:g}) scale({tam / 600:.5f}) translate(-212 -212)">{base}'
            f'<path d="{LOGO_M}" fill="{m}"/><path d="{LOGO_G}" fill="{g}"/></g>')


def _fondo(c):
    return f'<path d="M0 0h100v100H0z" fill="{c}"/>'


def _linea(d, color, w, extra=""):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def _puntos(ps, r, color, extra=""):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" {extra}/>' for x, y in ps)


def supportly():
    return (_fondo("#1D4ED8") + '<rect x="12" y="18" width="52" height="38" rx="5" fill="#93C5FD"/>'
            '<rect x="34" y="40" width="54" height="40" rx="5" fill="#FFF"/><rect x="34" y="40" width="54" height="9" rx="4" fill="#DBEAFE"/>'
            '<path d="M52 54l22 9-9 3 6 9-5 3-5-9-7 6z" fill="#FF5A1F"/>')


def rutas():
    return (_fondo("#F4EFE6") + _linea("M-4 30H38L70 62V104", "#E6007E", 8) + _linea("M26-4V52L54 80H104", "#0072CE", 8)
            + _linea("M-4 86H30L84 32V-4", "#F26B21", 8)
            + _puntos([(26, 30), (51, 43), (70, 46), (40, 76), (70, 80)], 4.6, "#FFF", 'stroke="#1A1A1A" stroke-width="2.4"'))


def weftscan():
    return (_fondo("#04211D") + "".join(f'<circle cx="50" cy="50" r="{r}" fill="none" stroke="#2DD4BF" stroke-opacity="{o}" stroke-width="1.6"/>'
                                         for r, o in ((14, .9), (28, .65), (42, .4), (56, .2)))
            + '<path d="M50 50L50 -6A56 56 0 0 1 98 22z" fill="#2DD4BF" fill-opacity=".4"/>' + _linea("M50 50L98 22", "#5EEAD4", 2.4)
            + _puntos([(70, 24), (31, 62), (63, 74)], 4, "#FFF") + _puntos([(50, 50)], 3, "#5EEAD4"))


def simulador():
    return (_fondo("#0B0F14") + '<path d="M0 0h100v17H0z" fill="#27313D"/>' + _puntos([(10, 8.5)], 3.2, "#FF5F57")
            + _puntos([(20, 8.5)], 3.2, "#FEBC2E") + _puntos([(30, 8.5)], 3.2, "#28C840")
            + _linea("M20 40l20 17-20 17", "#4ADE80", 9) + _linea("M50 75h30", "#FFF", 9))


def office():
    return (_fondo("#D83B01") + '<circle cx="50" cy="50" r="62" fill="#F25022"/><circle cx="50" cy="50" r="42" fill="#FF8A5B"/>'
            + _linea("M50 20v40M32 44l18 18 18-18", "#FFF", 9) + _linea("M28 80h44", "#FFF", 9))


def side_b():
    return (_fondo("#E9DFC9") + '<circle cx="66" cy="50" r="44" fill="#141414"/>'
            + "".join(f'<circle cx="66" cy="50" r="{r}" fill="none" stroke="#3A3A3A" stroke-width="1.2"/>' for r in (38, 32, 26))
            + '<circle cx="66" cy="50" r="17" fill="#E11D48"/><circle cx="66" cy="50" r="3.4" fill="#E9DFC9"/>'
            '<path d="M0 0h30v100H0z" fill="#E11D48"/>' + _linea("M15 16v68", "#E9DFC9", 3))


def toolkit():
    franjas = "".join(f'<path d="M{x} 0h16l-100 100h-16z" fill="#161616"/>' for x in range(0, 210, 34))
    return (_fondo("#FFC400") + franjas + '<circle cx="50" cy="50" r="31" fill="#FFC400"/>'
            '<path d="M66 34a13 13 0 0 0-17 15L33 65a5.6 5.6 0 0 0 8 8l16-16a13 13 0 0 0 15-17l-8 8-7-2-2-7z" fill="#161616"/>')


def qr():
    filas = ("1111111010111", "1000001001001", "1011101011101", "1011101000111", "1011101010101", "1000001011001", "1111111010101",
             "0000000011010", "1101011100111", "0110100101100", "1011011010011", "0100110111010", "1110101001101")
    modulos = "".join(f"M{8 + c * 6.46:.1f} {8 + f * 6.46:.1f}h6.6v6.6h-6.6z" for f, fila in enumerate(filas) for c, v in enumerate(fila) if v == "1")
    return _fondo("#FFF") + f'<path d="{modulos}" fill="#0B3D2E"/><rect x="56" y="56" width="36" height="36" rx="9" fill="#16A34A"/>' + _linea("M65 75l7 7 12-15", "#FFF", 5)


def precio():
    return (_fondo("#0B1220") + '<path d="M0 30L18 24 34 40 50 34 66 60 82 54 100 74V100H0z" fill="#22C55E" fill-opacity=".22"/>'
            + _linea("M-4 31L18 24 34 40 50 34 66 60 82 54 104 78", "#22C55E", 5) + _puntos([(66, 60)], 7, "#FFF") + _puntos([(66, 60)], 3.4, "#22C55E"))


def precio_clic():
    return (_fondo("#16A34A") + '<path d="M14 26h40a8 8 0 0 1 6 2.6l22 22a5 5 0 0 1 0 7L60 80a8 8 0 0 1-6 2.6H14a6 6 0 0 1-6-6V32a6 6 0 0 1 6-6z" fill="#FFF"/>'
            '<circle cx="68" cy="50" r="5" fill="#16A34A"/>' + _linea("M20 42h30M20 56h14", "#14532D", 6)
            + '<path d="M40 56l34 14-14 5 9 15-8 5-9-15-10 11z" fill="#0B1F12" stroke="#FFF" stroke-width="3" stroke-linejoin="round"/>')


def museo():
    return (_fondo("#7F1D1D") + '<path d="M0 84h100v16H0z" fill="#3B0A0A"/><path d="M20 14h60v58H20z" fill="#D4A017"/><path d="M26 20h48v46H26z" fill="#FDE7B0"/>'
            '<circle cx="60" cy="34" r="8" fill="#E4572E"/><path d="M26 54q12-16 24-4t24-6v22H26z" fill="#1D5C63"/><path d="M26 61q16-9 48 0v5H26z" fill="#0F3438"/>')


def ags():
    return (_fondo("#F1E4D1") + '<path d="M50 20a21 21 0 0 0-21 21v17l-8 12h58l-8-12V41a21 21 0 0 0-21-21zM41 75a9 9 0 0 0 18 0z" fill="#B45309"/>'
            + _linea("M18 18l64 64", "#F1E4D1", 13) + _linea("M18 18l64 64", "#1A1A1A", 6))


def matthew_os():
    return ('<path d="M0 0h100v40H0z" fill="#3B1D40"/><path d="M0 34h100v30H0z" fill="#8A2F4D"/><path d="M0 52h100v48H0z" fill="#E2683C"/>'
            '<path d="M0 70q26-16 52-4t48-8v42H0z" fill="#7A2B3A"/><path d="M0 84q34-12 62-2t38-4v22H0z" fill="#3A1522"/>' + logo(29, 24, 42))


def mantenimiento():
    dientes = "".join(f'<rect x="43" y="6" width="14" height="88" rx="3" transform="rotate({a} 50 50)" fill="#FFE8D6"/>' for a in range(0, 180, 30))
    return _fondo("#F2600C") + dientes + '<circle cx="50" cy="50" r="33" fill="#FFE8D6"/><circle cx="50" cy="50" r="16" fill="#F2600C"/>'


def soporte():
    return (_fondo("#2563EB") + _linea("M18 62V52a32 32 0 0 1 64 0v10", "#FFF", 8)
            + '<rect x="11" y="54" width="18" height="28" rx="7" fill="#FFD166"/><rect x="71" y="54" width="18" height="28" rx="7" fill="#FFD166"/>'
            + _linea("M80 82q-4 10-22 9", "#FFF", 5))


def programacion():
    return (_fondo("#0F5132") + _linea("M36 12q-14 0-14 14v10q0 14-12 14 12 0 12 14v10q0 14 14 14", "#1ED760", 10)
            + _linea("M64 12q14 0 14 14v10q0 14 12 14-12 0-12 14v10q0 14-14 14", "#1ED760", 10) + _puntos([(38, 50), (50, 50), (62, 50)], 4.4, "#FFF"))


def bases():
    discos = "".join(f'<path d="M18 {y}v15c0 7 14 12 32 12s32-5 32-12V{y}z" fill="{c}"/><ellipse cx="50" cy="{y}" rx="32" ry="11" fill="{t}"/>'
                     for y, c, t in ((66, "#5B21B6", "#8B5CF6"), (44, "#6D28D9", "#A78BFA"), (22, "#7C3AED", "#EDE9FE")))
    return _fondo("#2E1065") + discos


def redes():
    nodos = [(50, 50), (20, 22), (80, 20), (84, 74), (26, 80)]
    return (_fondo("#0D9488") + _linea("".join(f"M50 50L{x} {y}" for x, y in nodos[1:]) + "M20 22L80 20M84 74L26 80", "#CCFBF1", 3)
            + _puntos(nodos[1:], 9, "#042F2E") + _puntos(nodos[1:], 4, "#CCFBF1") + _puntos(nodos[:1], 15, "#FFF") + _puntos(nodos[:1], 6, "#0D9488"))


def seguridad():
    return (_fondo("#9F1239") + '<circle cx="50" cy="50" r="40" fill="#FFF1F2"/><path d="M50 24a14 14 0 0 1 7 26l6 26H37l6-26a14 14 0 0 1 7-26z" fill="#9F1239"/>')


def poner(lienzo, dibujo, x, y, tam, radio=4):
    lienzo.add(f'<g {lienzo.recorte(x, y, tam, tam, radio)}><g transform="translate({x:g} {y:g}) scale({tam / 100:g})">{dibujo()}</g></g>')
