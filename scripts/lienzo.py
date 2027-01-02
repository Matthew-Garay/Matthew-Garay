"""Lienzo SVG con el texto convertido en trazos.

GitHub no permite cargar fuentes dentro de un SVG, así que cada letra de Figtree se dibuja como
trazo: el perfil se ve igual en todos los equipos. Cada letra se guarda una vez y se reutiliza.
"""
from functools import lru_cache
from html import escape
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen

FUENTE = hb.Face(hb.Blob.from_file_path(str(Path(__file__).parent / "fuente" / "Figtree.ttf")))
EM = FUENTE.upem

NEGRO, PANEL, ELEVADO, REALCE = "#000", "#121212", "#1F1F1F", "#2A2A2A"
BLANCO, GRIS, VERDE = "#FFF", "#B3B3B3", "#1ED760"
ANCHO, MARGEN = 880, 8   # ancho de cada pieza y borde negro alrededor del panel


@lru_cache(None)
def _fuente(peso):
    f = hb.Font(FUENTE)
    f.set_variations({"wght": peso})
    return f


@lru_cache(None)
def _letra(peso, gid):
    pluma = SVGPathPen(None, ntos=lambda v: str(round(v)))
    _fuente(peso).draw_glyph_with_pen(gid, pluma)
    return pluma.getCommands()


@lru_cache(None)
def _componer(texto, peso):
    if not texto:
        return []
    buf = hb.Buffer()
    buf.add_str(texto)
    buf.guess_segment_properties()
    hb.shape(_fuente(peso), buf)
    faltan = [texto[i.cluster] for i in buf.glyph_infos if i.codepoint == 0]
    if faltan:
        raise ValueError(f"Figtree no tiene {faltan} en {texto!r}")
    return [(i.codepoint, p.x_advance, p.x_offset) for i, p in zip(buf.glyph_infos, buf.glyph_positions)]


def medir(texto, tam, peso=400, espaciado=0):
    letras = _componer(str(texto), peso)
    return sum(a for _, a, _ in letras) * tam / EM + espaciado * max(0, len(letras) - 1)


def recortar(texto, tam, peso, maximo):
    if medir(texto, tam, peso) <= maximo:
        return texto
    while texto and medir(texto.rstrip() + "…", tam, peso) > maximo:
        texto = texto[:-1]
    return texto.rstrip() + "…"


def envolver(texto, tam, peso, maximo):
    lineas, actual = [], ""
    for palabra in texto.split():
        prueba = f"{actual} {palabra}".strip()
        if actual and medir(prueba, tam, peso) > maximo:
            lineas.append(actual)
            actual = palabra
        else:
            actual = prueba
    return lineas + ([actual] if actual else [])


class Lienzo:
    """Una pieza del perfil. Las piezas se apilan sin huecos y forman una sola ventana.

    tramo: parte del ancho que ocupa la pieza. Varias piezas en la misma fila permiten un enlace distinto en cada una;
    todas dibujan con las coordenadas de la ventana completa.
    """

    def __init__(self, alto, etiqueta, arriba=False, abajo=False, panel=True, tramo=(0, ANCHO)):
        self.tramo, self.h, self.etiqueta = tramo, alto, etiqueta
        self.partes, self.defs, self.estilos, self.letras, self._n = [], [], [], {}, 0
        # Solo la primera y la última pieza redondean las esquinas de la ventana.
        r, r2 = (12 if arriba else 0), (12 if abajo else 0)
        self.add(f'<path d="M{r} 0H{ANCHO - r}q{r} 0 {r} {r}V{alto - r2}q0 {r2} {-r2} {r2}H{r2}q{-r2} 0 {-r2} {-r2}V{r}q0 {-r} {r} {-r}z" fill="{NEGRO}"/>')
        if panel:
            self.rect(MARGEN, 0, ANCHO - 2 * MARGEN, alto, PANEL)

    def id(self):
        self._n += 1
        return f"i{self._n}"

    def add(self, s):
        self.partes.append(s)

    def rect(self, x, y, w, h, color, r=0, extra=""):
        self.add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r:g}" fill="{color}" {extra}/>')

    def circulo(self, x, y, r, color, extra=""):
        self.add(f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{color}" {extra}/>')

    def degradado(self, *paradas, vertical=True):
        """paradas: (posición, color, opacidad). Devuelve el valor para fill."""
        i = self.id()
        fin = 'x2="0" y2="1"' if vertical else 'x2="1" y2="1"'
        self.defs.append(f'<linearGradient id="{i}" x1="0" y1="0" {fin}>' + "".join(
            f'<stop offset="{p}" stop-color="{c}" stop-opacity="{o}"/>' for p, c, o in paradas) + "</linearGradient>")
        return f"url(#{i})"

    def recorte(self, x, y, w, h, r):
        i = self.id()
        self.defs.append(f'<clipPath id="{i}"><rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r:g}"/></clipPath>')
        return f'clip-path="url(#{i})"'

    def txt(self, x, y, texto, tam, peso=400, color=BLANCO, ancla="izq", espaciado=0, clase=""):
        """Dibuja texto y devuelve la x donde termina."""
        texto = str(texto)
        ancho = medir(texto, tam, peso, espaciado)
        x0 = x - {"izq": 0, "centro": ancho / 2, "der": ancho}[ancla]
        if x0 < self.tramo[0] or x0 + ancho > self.tramo[1]:
            raise ValueError(f"El texto no cabe: {texto!r}")
        e, cx, usos = tam / EM, 0, []
        for gid, avance, dx in _componer(texto, peso):
            d = _letra(peso, gid)
            if d:
                k = self.letras.setdefault((peso, gid), (f"g{len(self.letras)}", d))[0]
                usos.append(f'<use href="#{k}" x="{round(cx + dx)}"/>')
            cx += avance + espaciado / e
        c = f' class="{clase}"' if clase else ""
        self.add(f'<g{c} fill="{color}" transform="translate({x0:.2f} {y:g}) scale({e:.5f} {-e:.5f})">{"".join(usos)}</g>')
        return x0 + ancho

    def trazo(self, x, y, d, color=GRIS, caja=16, tam=16, relleno=True, grosor=1.5):
        """Icono: trazo d dibujado en una caja cuadrada y llevado a tam px."""
        modo = f'fill="{color}"' if relleno else (
            f'fill="none" stroke="{color}" stroke-width="{grosor}" stroke-linecap="round" stroke-linejoin="round"')
        self.add(f'<path transform="translate({x:g} {y:g}) scale({tam / caja:g})" {modo} d="{d}"/>')

    def svg(self):
        defs = "".join(f'<path id="{k}" d="{d}"/>' for k, d in self.letras.values()) + "".join(self.defs)
        estilo = f"<style>{''.join(self.estilos)}</style>" if self.estilos else ""
        # preserveAspectRatio="none": la pieza llena su caja exacta y no quedan rayas entre una y otra.
        x, w = self.tramo[0], self.tramo[1] - self.tramo[0]
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{self.h}" viewBox="{x:g} 0 {w:g} {self.h}" '
                f'preserveAspectRatio="none" role="img" aria-label="{escape(self.etiqueta)}">{estilo}<defs>{defs}</defs>{"".join(self.partes)}</svg>\n')
