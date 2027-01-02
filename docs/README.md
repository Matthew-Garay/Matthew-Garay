<div align="center">

<img src="iconos/logo.svg" alt="Logo MG" width="88" height="88">

# GitHub profile of Matthew Garay

**My GitHub profile, designed like a music app. A Python script reads the real data from the GitHub API and draws every piece as SVG: projects are songs, work areas are albums and my bio is the lyrics.**

<br>

**English** &nbsp;·&nbsp; [Español](README.es.md) &nbsp;·&nbsp; [Français](README.fr.md) &nbsp;·&nbsp; [Deutsch](README.de.md) &nbsp;·&nbsp; [中文](README.zh.md) &nbsp;·&nbsp; [العربية](README.ar.md) &nbsp;·&nbsp; [हिन्दी](README.hi.md)

<br>

<p align="center">
  <a href="https://github.com/Matthew-Garay"><img src="capturas/perfil.webp" alt="View the profile" width="846"></a><br>
  <sub><b>Profile</b> · artist page and featured projects</sub>
</p>

<p align="center">
  <img src="capturas/proyectos.webp" alt="" width="846"><br>
  <sub><b>Projects</b> · covers and latest releases</sub>
</p>

<table>
  <tr>
    <td width="50%" align="center" valign="top"><img src="capturas/letra.webp" alt="" width="420"><br><sub><b>Lyrics</b> · the bio, line by line</sub></td>
    <td width="50%" align="center" valign="top"><img src="capturas/resumen.webp" alt="" width="420"><br><sub><b>Year summary</b> · commits, languages and streak</sub></td>
  </tr>
</table>

</div>

<br>

## How to use

<table>
  <tr>
    <td width="33%" valign="top"><b>1 · Update the figures</b><br><sub>Run one script. It rewrites the images and the README.</sub></td>
    <td width="33%" valign="top"><b>2 · Change the content</b><br><sub>Projects, albums, bio and contact are lists at the top of the script.</sub></td>
    <td width="33%" valign="top"><b>3 · Make your own</b><br><sub>Fork it, put in your name and your repositories.</sub></td>
  </tr>
</table>

> [!IMPORTANT]
> Do not edit <code>README.md</code> by hand. The script writes it again each time.

### 1 · Update the figures

Install the two libraries (first time only):

```powershell
git clone https://github.com/Matthew-Garay/Matthew-Garay.git
cd Matthew-Garay
python -m pip install -r requirements.txt
```

Run the generator. The token is only used to read your data and is not saved:

```powershell
$env:GITHUB_TOKEN = gh auth token
python scripts/generar.py
```

Check the result before you commit it:

```powershell
python scripts/prueba_generar.py
git diff --stat
```

### 2 · Change the content

Open <code>scripts/generar.py</code> and edit the section marked <code>EDITA AQUÍ</code>.

| What | Where |
| --- | --- |
| Projects, each with its technologies and button. The first one plays; the first five go in Populares and the rest in the grid | `PISTAS` |
| Bio, shown as lyrics | `LETRA` |
| Albums: one per work area, with its songs | `ALBUMES` |
| Technologies, as text | `CREDITOS` |
| Links in Contact | `CONTACTO` |
| Drawing of each cover, in a 100 × 100 box | `scripts/portadas.py` |

### 3 · Make your own

Fork the repository and give it the same name as your GitHub user. Change <code>USUARIO</code>, <code>NOMBRE</code>, <code>TITULAR</code> and <code>WEB</code>, replace the lists with your data and draw your logo in <code>scripts/portadas.py</code>.

## Requirements

<table>
  <tr>
    <td align="center" valign="top" width="56"><img src="iconos/python.svg" alt="" width="40" height="40"></td>
    <td valign="top"><b>Python 3.10 or later</b><br><sub>Check with <code>python --version</code>.</sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="56"><img src="iconos/clave.svg" alt="" width="40" height="40"></td>
    <td valign="top"><b>GitHub token</b><br><sub>The one from GitHub CLI is enough: <code>gh auth token</code>.</sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="56"><img src="iconos/network.svg" alt="" width="40" height="40"></td>
    <td valign="top"><b>Internet connection</b><br><sub>To read the GitHub API. The tests do not need it.</sub></td>
  </tr>
</table>

## Project structure

```text
Matthew-Garay/
├── README.md                           profile page (generated)
├── assets/                             images of the profile (generated)
├── scripts/generar.py                  reads the API and builds the pieces
├── scripts/lienzo.py                   turns text into outlines and writes the SVG
├── scripts/portadas.py                 covers of the projects and albums
├── scripts/tecnologias.json            technology icons
├── scripts/prueba_generar.py           tests, with no network
├── scripts/fuente/                     Figtree font and its licence
├── docs/                               this documentation, in 7 languages
├── .github/workflows/ci.yml            tests and link check on every push
└── .github/workflows/actualizar.yml    updates the figures every Sunday
```

## FAQ

<details>
<summary><b>Are the figures real?</b></summary>

Yes. Commits, versions, dates, languages and streak come from the GitHub API on the day the script runs. With your own token the total also counts private contributions.

</details>

<details>
<summary><b>Does it update by itself?</b></summary>

Yes, every Sunday, with a GitHub Actions workflow (<code>.github/workflows/actualizar.yml</code>). To update it at any other time, open <b>Actions → Actualizar cifras → Run workflow</b> or run the script.

</details>

<details>
<summary><b>Why is the text drawn as outlines?</b></summary>

GitHub does not load fonts inside an SVG. With outlines the profile looks the same on every computer. Screen readers use the alternative text of each image.

</details>

<details>
<summary><b>Why do I not see the animations?</b></summary>

The equaliser, the lyrics and the progress bar stop when your system asks for reduced motion.

</details>

<details>
<summary><b>Is it related to Spotify?</b></summary>

No. The design is inspired by its app. It does not use its logo or its font, and the covers are original.

</details>

## Contact

<div align="center">

<a href="https://matthewgaray.dev" title="Website"><img src="iconos/web.svg" alt="Website" width="52" height="52"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="https://github.com/Matthew-Garay" title="GitHub"><img src="iconos/github.svg" alt="GitHub" width="52" height="52"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="https://www.linkedin.com/in/matthewgarayperez/" title="LinkedIn"><img src="iconos/linkedin.svg" alt="LinkedIn" width="52" height="52"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="mailto:1911.garay.perez@gmail.com" title="Gmail"><img src="iconos/gmail.svg" alt="Gmail" width="52" height="52"></a>

<br>

---

<sub><b>Matthew Garay</b> &nbsp;·&nbsp; MIT License</sub><br>
<sub>Figtree font under the <a href="../scripts/fuente/OFL.txt">SIL Open Font License</a>. Brand icons by <a href="https://simpleicons.org">Simple Icons</a>. Spotify is a trademark of Spotify AB; this project is not affiliated with it.</sub>

</div>
