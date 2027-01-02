"""Genera el perfil con datos inventados, sin red, y revisa el resultado.

Uso: python scripts/prueba_generar.py
"""
import re
import tempfile
import unittest
import xml.etree.ElementTree as ET
from datetime import date, timedelta
from pathlib import Path

import generar
from lienzo import Lienzo

HOY = date(2026, 12, 31)


def datos(repos):
    return {
        "repos": repos, "lenguajes": [("JavaScript", 900), ("Visual Basic .NET", 100)], "commits_anio": 12345,
        "contribuciones": 23456, "semanas": [i % 9 for i in range(53)],
        "dias": [(HOY - timedelta(days=370 - i), i % 3) for i in range(371)], "hoy": HOY,
    }


class Perfil(unittest.TestCase):
    def generar(self, repos):
        carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        raiz = Path(carpeta.name)
        generar.generar(datos(repos), raiz)
        return raiz, (raiz / "README.md").read_text(encoding="utf-8")

    def test_piezas_validas_y_sin_sobrantes(self):
        completo = {p[0]: {"_commits": 1234, "_version": "v10.20.30", "_lanzado": "2026-12-31T05:00:00Z",
                          "_url": "https://x/releases/v10", "pushed_at": "2026-12-31T05:00:00Z"} for p in generar.PISTAS}
        for repos in (completo, {}):  # también si la API no devuelve un repositorio
            raiz, readme = self.generar(repos)
            usadas = re.findall(r'src="assets/([^"]+)"', readme)
            self.assertEqual(sorted(usadas), sorted(f.name for f in (raiz / "assets").iterdir()))
            for f in (raiz / "assets").iterdir():
                alto = int(ET.parse(f).getroot().get("height"))
                self.assertGreaterEqual(alto, generar.FILA, f.name)  # más baja deja rayas en el teléfono

    def test_cada_proyecto_y_contacto_tiene_enlace(self):
        _, readme = self.generar({})
        for url in [f"https://github.com/{generar.USUARIO}/{p[0]}" for p in generar.PISTAS] + [p[6][1] for p in generar.PISTAS] + [c[3] for c in generar.CONTACTO]:
            self.assertIn(f'<a href="{url}">', readme)

    def test_cada_fila_llena_el_ancho_sin_pasarse(self):
        _, readme = self.generar({})
        for fila in re.findall(r"^.*<img.*$", readme, re.M):
            total = sum(float(a) for a in re.findall(r'width="([\d.]+)%"', fila))
            self.assertTrue(99.99 <= total <= 100, f"{total} %: {fila[:90]}")

    def test_fecha_en_hora_de_mexico(self):
        self.assertEqual(generar.fecha_local("2027-01-01T05:30:00Z"), date(2026, 12, 31))

    def test_texto_que_no_cabe_falla(self):
        with self.assertRaises(ValueError):
            Lienzo(50, "x").txt(800, 20, "Texto demasiado largo", 30)

    def test_el_repo_esta_al_dia(self):
        readme = (generar.RAIZ / "README.md").read_text(encoding="utf-8")
        for p in generar.PISTAS:
            self.assertIn(f"/{p[0]}\"", readme, "falta ejecutar scripts/generar.py")


if __name__ == "__main__":
    unittest.main()
