<div align="center">

<img src="iconos/logo.svg" alt="Logo MG" width="88" height="88">

# Profil GitHub de Matthew Garay

**Mon profil GitHub, conçu comme une application de musique. Un script Python lit les données réelles de l’API GitHub et dessine chaque élément en SVG : les projets sont des chansons, les domaines de travail sont des albums et ma biographie tient lieu de paroles.**

<br>

[English](README.md) &nbsp;·&nbsp; [Español](README.es.md) &nbsp;·&nbsp; **Français** &nbsp;·&nbsp; [Deutsch](README.de.md) &nbsp;·&nbsp; [中文](README.zh.md) &nbsp;·&nbsp; [العربية](README.ar.md) &nbsp;·&nbsp; [हिन्दी](README.hi.md)

<br>

<p align="center">
  <a href="https://github.com/Matthew-Garay"><img src="capturas/perfil.webp" alt="Voir le profil" width="846"></a><br>
  <sub><b>Profil</b> · page d’artiste et projets à la une</sub>
</p>

<p align="center">
  <img src="capturas/proyectos.webp" alt="" width="846"><br>
  <sub><b>Projets</b> · pochettes et dernières versions</sub>
</p>

<table>
  <tr>
    <td width="50%" align="center" valign="top"><img src="capturas/letra.webp" alt="" width="420"><br><sub><b>Paroles</b> · la biographie, ligne par ligne</sub></td>
    <td width="50%" align="center" valign="top"><img src="capturas/resumen.webp" alt="" width="420"><br><sub><b>Bilan de l’année</b> · commits, langages et série</sub></td>
  </tr>
</table>

</div>

<br>

## Utilisation

<table>
  <tr>
    <td width="33%" valign="top"><b>1 · Actualiser les chiffres</b><br><sub>Lancez un script. Il réécrit les images et le README.</sub></td>
    <td width="33%" valign="top"><b>2 · Modifier le contenu</b><br><sub>Projets, albums, biographie et contact sont des listes au début du script.</sub></td>
    <td width="33%" valign="top"><b>3 · Créer le vôtre</b><br><sub>Faites un fork, mettez votre nom et vos dépôts.</sub></td>
  </tr>
</table>

> [!IMPORTANT]
> Ne modifiez pas <code>README.md</code> à la main. Le script le réécrit à chaque fois.

### 1 · Actualiser les chiffres

Installez les deux bibliothèques (la première fois seulement) :

```powershell
git clone https://github.com/Matthew-Garay/Matthew-Garay.git
cd Matthew-Garay
python -m pip install -r requirements.txt
```

Lancez le générateur. Le jeton sert uniquement à lire vos données et n’est pas enregistré :

```powershell
$env:GITHUB_TOKEN = gh auth token
python scripts/generar.py
```

Vérifiez le résultat avant le commit :

```powershell
python scripts/prueba_generar.py
git diff --stat
```

### 2 · Modifier le contenu

Ouvrez <code>scripts/generar.py</code> et modifiez la section <code>EDITA AQUÍ</code>.

| Quoi | Où |
| --- | --- |
| Projets, chacun avec ses technologies et son bouton. Le premier est en lecture ; les cinq premiers vont dans Populares, les autres dans la grille | `PISTAS` |
| Biographie, affichée comme des paroles | `LETRA` |
| Albums : un par domaine, avec ses chansons | `ALBUMES` |
| Technologies, en texte | `CREDITOS` |
| Liens de contact | `CONTACTO` |
| Dessin de chaque pochette, dans un carré de 100 × 100 | `scripts/portadas.py` |

### 3 · Créer le vôtre

Faites un fork et donnez au dépôt le même nom que votre compte GitHub. Modifiez <code>USUARIO</code>, <code>NOMBRE</code>, <code>TITULAR</code> et <code>WEB</code>, remplacez les listes par vos données et dessinez votre logo dans <code>scripts/portadas.py</code>.

## Configuration requise

<table>
  <tr>
    <td align="center" valign="top" width="56"><img src="iconos/python.svg" alt="" width="40" height="40"></td>
    <td valign="top"><b>Python 3.10 ou ultérieur</b><br><sub>Vérifiez avec <code>python --version</code>.</sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="56"><img src="iconos/clave.svg" alt="" width="40" height="40"></td>
    <td valign="top"><b>Jeton GitHub</b><br><sub>Celui de GitHub CLI suffit : <code>gh auth token</code>.</sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="56"><img src="iconos/network.svg" alt="" width="40" height="40"></td>
    <td valign="top"><b>Connexion internet</b><br><sub>Pour lire l’API GitHub. Les tests n’en ont pas besoin.</sub></td>
  </tr>
</table>

## Structure du projet

```text
Matthew-Garay/
├── README.md                           page du profil (générée)
├── assets/                             images du profil (générées)
├── scripts/generar.py                  lit l’API et assemble les éléments
├── scripts/lienzo.py                   convertit le texte en tracés et écrit le SVG
├── scripts/portadas.py                 pochettes des projets et des albums
├── scripts/tecnologias.json            icônes des technologies
├── scripts/prueba_generar.py           tests, sans réseau
├── scripts/fuente/                     police Figtree et sa licence
├── docs/                               cette documentation, en 7 langues
├── .github/workflows/ci.yml            tests et vérification des liens à chaque push
└── .github/workflows/actualizar.yml    actualise les chiffres chaque dimanche
```

## Questions fréquentes

<details>
<summary><b>Les chiffres sont-ils réels ?</b></summary>

Oui. Commits, versions, dates, langages et série viennent de l’API GitHub le jour où le script est lancé. Avec votre propre jeton, le total inclut aussi les contributions privées.

</details>

<details>
<summary><b>Se met-il à jour tout seul ?</b></summary>

Oui, chaque dimanche, grâce à un workflow GitHub Actions (<code>.github/workflows/actualizar.yml</code>). Pour l’actualiser à un autre moment, ouvrez <b>Actions → Actualizar cifras → Run workflow</b> ou lancez le script.

</details>

<details>
<summary><b>Pourquoi le texte est-il dessiné en tracés ?</b></summary>

GitHub ne charge pas de polices dans un SVG. Avec des tracés, le profil est identique sur tous les ordinateurs. Les lecteurs d’écran utilisent le texte alternatif de chaque image.

</details>

<details>
<summary><b>Pourquoi je ne vois pas les animations ?</b></summary>

L’égaliseur, les paroles et la barre de progression s’arrêtent quand votre système demande de réduire les animations.

</details>

<details>
<summary><b>Y a-t-il un lien avec Spotify ?</b></summary>

Non. Le design s’inspire de son application. Il n’utilise ni son logo ni sa police, et les pochettes sont originales.

</details>

## Contact

<div align="center">

<a href="https://matthewgaray.dev" title="Site web"><img src="iconos/web.svg" alt="Site web" width="52" height="52"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="https://github.com/Matthew-Garay" title="GitHub"><img src="iconos/github.svg" alt="GitHub" width="52" height="52"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="https://www.linkedin.com/in/matthewgarayperez/" title="LinkedIn"><img src="iconos/linkedin.svg" alt="LinkedIn" width="52" height="52"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="mailto:1911.garay.perez@gmail.com" title="Gmail"><img src="iconos/gmail.svg" alt="Gmail" width="52" height="52"></a>

<br>

---

<sub><b>Matthew Garay</b> &nbsp;·&nbsp; Licence MIT</sub><br>
<sub>Police Figtree sous <a href="../scripts/fuente/OFL.txt">SIL Open Font License</a>. Icônes de marques par <a href="https://simpleicons.org">Simple Icons</a>. Spotify est une marque de Spotify AB ; ce projet n’y est pas affilié.</sub>

</div>
