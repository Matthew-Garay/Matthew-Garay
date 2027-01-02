<div align="center">

<img src="iconos/logo.svg" alt="Logo MG" width="88" height="88">

# Perfil de GitHub de Matthew Garay

**Mi perfil de GitHub con el diseño de una app de música. Un script de Python lee los datos reales de la API de GitHub y dibuja cada pieza en SVG: los proyectos son canciones, las áreas de trabajo son álbumes y mi biografía es la letra.**

<br>

[English](README.md) &nbsp;·&nbsp; **Español** &nbsp;·&nbsp; [Français](README.fr.md) &nbsp;·&nbsp; [Deutsch](README.de.md) &nbsp;·&nbsp; [中文](README.zh.md) &nbsp;·&nbsp; [العربية](README.ar.md) &nbsp;·&nbsp; [हिन्दी](README.hi.md)

<br>

<p align="center">
  <a href="https://github.com/Matthew-Garay"><img src="capturas/perfil.webp" alt="Ver el perfil" width="846"></a><br>
  <sub><b>Perfil</b> · página de artista y proyectos destacados</sub>
</p>

<p align="center">
  <img src="capturas/proyectos.webp" alt="" width="846"><br>
  <sub><b>Proyectos</b> · portadas y últimos lanzamientos</sub>
</p>

<table>
  <tr>
    <td width="50%" align="center" valign="top"><img src="capturas/letra.webp" alt="" width="420"><br><sub><b>Letra</b> · la biografía, línea por línea</sub></td>
    <td width="50%" align="center" valign="top"><img src="capturas/resumen.webp" alt="" width="420"><br><sub><b>Resumen del año</b> · commits, lenguajes y racha</sub></td>
  </tr>
</table>

</div>

<br>

## Cómo usarlo

<table>
  <tr>
    <td width="33%" valign="top"><b>1 · Actualizar las cifras</b><br><sub>Ejecuta un script. Reescribe las imágenes y el README.</sub></td>
    <td width="33%" valign="top"><b>2 · Cambiar el contenido</b><br><sub>Proyectos, álbumes, biografía y contacto son listas al inicio del script.</sub></td>
    <td width="33%" valign="top"><b>3 · Hacer el tuyo</b><br><sub>Haz un fork, pon tu nombre y tus repositorios.</sub></td>
  </tr>
</table>

> [!IMPORTANT]
> No edites <code>README.md</code> a mano. El script lo escribe de nuevo cada vez.

### 1 · Actualizar las cifras

Instala las dos bibliotecas (solo la primera vez):

```powershell
git clone https://github.com/Matthew-Garay/Matthew-Garay.git
cd Matthew-Garay
python -m pip install -r requirements.txt
```

Ejecuta el generador. El token solo se usa para leer tus datos y no se guarda:

```powershell
$env:GITHUB_TOKEN = gh auth token
python scripts/generar.py
```

Revisa el resultado antes de hacer commit:

```powershell
python scripts/prueba_generar.py
git diff --stat
```

### 2 · Cambiar el contenido

Abre <code>scripts/generar.py</code> y edita la sección marcada <code>EDITA AQUÍ</code>.

| Qué | Dónde |
| --- | --- |
| Proyectos, cada uno con sus tecnologías y su botón. El primero suena; los cinco primeros van en Populares y los demás en la cuadrícula | `PISTAS` |
| Biografía, que se muestra como letra | `LETRA` |
| Álbumes: uno por área de trabajo, con sus canciones | `ALBUMES` |
| Tecnologías, en texto | `CREDITOS` |
| Enlaces de Contacto | `CONTACTO` |
| Dibujo de cada portada, en un cuadro de 100 × 100 | `scripts/portadas.py` |

### 3 · Hacer el tuyo

Haz un fork y ponle al repositorio el mismo nombre que tu usuario de GitHub. Cambia <code>USUARIO</code>, <code>NOMBRE</code>, <code>TITULAR</code> y <code>WEB</code>, reemplaza las listas con tus datos y dibuja tu logo en <code>scripts/portadas.py</code>.

## Requisitos

<table>
  <tr>
    <td align="center" valign="top" width="56"><img src="iconos/python.svg" alt="" width="40" height="40"></td>
    <td valign="top"><b>Python 3.10 o posterior</b><br><sub>Compruébalo con <code>python --version</code>.</sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="56"><img src="iconos/clave.svg" alt="" width="40" height="40"></td>
    <td valign="top"><b>Token de GitHub</b><br><sub>Basta con el de GitHub CLI: <code>gh auth token</code>.</sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="56"><img src="iconos/network.svg" alt="" width="40" height="40"></td>
    <td valign="top"><b>Conexión a internet</b><br><sub>Para leer la API de GitHub. Las pruebas no la necesitan.</sub></td>
  </tr>
</table>

## Estructura del proyecto

```text
Matthew-Garay/
├── README.md                           página del perfil (generada)
├── assets/                             imágenes del perfil (generadas)
├── scripts/generar.py                  lee la API y arma las piezas
├── scripts/lienzo.py                   convierte el texto en trazos y escribe el SVG
├── scripts/portadas.py                 portadas de los proyectos y álbumes
├── scripts/tecnologias.json            iconos de las tecnologías
├── scripts/prueba_generar.py           pruebas, sin red
├── scripts/fuente/                     fuente Figtree y su licencia
├── docs/                               esta documentación, en 7 idiomas
├── .github/workflows/ci.yml            pruebas y revisión de enlaces en cada push
└── .github/workflows/actualizar.yml    actualiza las cifras cada domingo
```

## Preguntas frecuentes

<details>
<summary><b>¿Las cifras son reales?</b></summary>

Sí. Commits, versiones, fechas, lenguajes y racha salen de la API de GitHub el día que se ejecuta el script. Con tu propio token, el total también cuenta las contribuciones privadas.

</details>

<details>
<summary><b>¿Se actualiza solo?</b></summary>

Sí, cada domingo, con un flujo de GitHub Actions (<code>.github/workflows/actualizar.yml</code>). Para actualizarlo en otro momento, abre <b>Actions → Actualizar cifras → Run workflow</b> o ejecuta el script.

</details>

<details>
<summary><b>¿Por qué el texto está dibujado como trazos?</b></summary>

GitHub no carga fuentes dentro de un SVG. Con trazos, el perfil se ve igual en todos los equipos. Los lectores de pantalla usan el texto alternativo de cada imagen.

</details>

<details>
<summary><b>¿Por qué no veo las animaciones?</b></summary>

El ecualizador, la letra y la barra de avance se detienen cuando tu sistema pide reducir el movimiento.

</details>

<details>
<summary><b>¿Tiene relación con Spotify?</b></summary>

No. El diseño está inspirado en su app. No usa su logo ni su fuente, y las portadas son originales.

</details>

## Contacto

<div align="center">

<a href="https://matthewgaray.dev" title="Página web"><img src="iconos/web.svg" alt="Página web" width="52" height="52"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="https://github.com/Matthew-Garay" title="GitHub"><img src="iconos/github.svg" alt="GitHub" width="52" height="52"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="https://www.linkedin.com/in/matthewgarayperez/" title="LinkedIn"><img src="iconos/linkedin.svg" alt="LinkedIn" width="52" height="52"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="mailto:1911.garay.perez@gmail.com" title="Gmail"><img src="iconos/gmail.svg" alt="Gmail" width="52" height="52"></a>

<br>

---

<sub><b>Matthew Garay</b> &nbsp;·&nbsp; Licencia MIT</sub><br>
<sub>Fuente Figtree con licencia <a href="../scripts/fuente/OFL.txt">SIL Open Font License</a>. Iconos de marcas de <a href="https://simpleicons.org">Simple Icons</a>. Spotify es una marca de Spotify AB; este proyecto no está afiliado.</sub>

</div>
