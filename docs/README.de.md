<div align="center">

<img src="iconos/logo.svg" alt="Logo MG" width="88" height="88">

# GitHub-Profil von Matthew Garay

**Mein GitHub-Profil im Stil einer Musik-App. Ein Python-Skript liest die echten Daten aus der GitHub-API und zeichnet jedes Element als SVG: Projekte sind Songs, Arbeitsbereiche sind Alben und meine Biografie ist der Songtext.**

<br>

[English](README.md) &nbsp;·&nbsp; [Español](README.es.md) &nbsp;·&nbsp; [Français](README.fr.md) &nbsp;·&nbsp; **Deutsch** &nbsp;·&nbsp; [中文](README.zh.md) &nbsp;·&nbsp; [العربية](README.ar.md) &nbsp;·&nbsp; [हिन्दी](README.hi.md)

<br>

<p align="center">
  <a href="https://github.com/Matthew-Garay"><img src="capturas/perfil.webp" alt="Profil ansehen" width="846"></a><br>
  <sub><b>Profil</b> · Künstlerseite und ausgewählte Projekte</sub>
</p>

<p align="center">
  <img src="capturas/proyectos.webp" alt="" width="846"><br>
  <sub><b>Projekte</b> · Cover und neueste Versionen</sub>
</p>

<table>
  <tr>
    <td width="50%" align="center" valign="top"><img src="capturas/letra.webp" alt="" width="420"><br><sub><b>Songtext</b> · die Biografie, Zeile für Zeile</sub></td>
    <td width="50%" align="center" valign="top"><img src="capturas/resumen.webp" alt="" width="420"><br><sub><b>Jahresrückblick</b> · Commits, Sprachen und Serie</sub></td>
  </tr>
</table>

</div>

<br>

## Verwendung

<table>
  <tr>
    <td width="33%" valign="top"><b>1 · Zahlen aktualisieren</b><br><sub>Ein Skript ausführen. Es schreibt die Bilder und die README neu.</sub></td>
    <td width="33%" valign="top"><b>2 · Inhalt ändern</b><br><sub>Projekte, Alben, Biografie und Kontakt sind Listen am Anfang des Skripts.</sub></td>
    <td width="33%" valign="top"><b>3 · Eigenes Profil bauen</b><br><sub>Forken, eigenen Namen und eigene Repositories eintragen.</sub></td>
  </tr>
</table>

> [!IMPORTANT]
> <code>README.md</code> nicht von Hand bearbeiten. Das Skript schreibt die Datei jedes Mal neu.

### 1 · Zahlen aktualisieren

Die zwei Bibliotheken installieren (nur beim ersten Mal):

```powershell
git clone https://github.com/Matthew-Garay/Matthew-Garay.git
cd Matthew-Garay
python -m pip install -r requirements.txt
```

Den Generator ausführen. Das Token dient nur zum Lesen der Daten und wird nicht gespeichert:

```powershell
$env:GITHUB_TOKEN = gh auth token
python scripts/generar.py
```

Das Ergebnis vor dem Commit prüfen:

```powershell
python scripts/prueba_generar.py
git diff --stat
```

### 2 · Inhalt ändern

<code>scripts/generar.py</code> öffnen und den Abschnitt <code>EDITA AQUÍ</code> bearbeiten.

| Was | Wo |
| --- | --- |
| Projekte, jedes mit Technologien und Schaltfläche. Das erste läuft; die ersten fünf stehen in Populares, die übrigen im Raster | `PISTAS` |
| Biografie, als Songtext dargestellt | `LETRA` |
| Alben: eines pro Arbeitsbereich, mit Songs | `ALBUMES` |
| Technologien, als Text | `CREDITOS` |
| Kontakt-Links | `CONTACTO` |
| Zeichnung jedes Covers, in einem Feld von 100 × 100 | `scripts/portadas.py` |

### 3 · Eigenes Profil bauen

Das Repository forken und ihm denselben Namen wie dem eigenen GitHub-Konto geben. <code>USUARIO</code>, <code>NOMBRE</code>, <code>TITULAR</code> und <code>WEB</code> ändern, die Listen durch eigene Daten ersetzen und das eigene Logo in <code>scripts/portadas.py</code> zeichnen.

## Systemanforderungen

<table>
  <tr>
    <td align="center" valign="top" width="56"><img src="iconos/python.svg" alt="" width="40" height="40"></td>
    <td valign="top"><b>Python 3.10 oder neuer</b><br><sub>Prüfen mit <code>python --version</code>.</sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="56"><img src="iconos/clave.svg" alt="" width="40" height="40"></td>
    <td valign="top"><b>GitHub-Token</b><br><sub>Das Token der GitHub CLI genügt: <code>gh auth token</code>.</sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="56"><img src="iconos/network.svg" alt="" width="40" height="40"></td>
    <td valign="top"><b>Internetverbindung</b><br><sub>Zum Lesen der GitHub-API. Die Tests brauchen sie nicht.</sub></td>
  </tr>
</table>

## Projektstruktur

```text
Matthew-Garay/
├── README.md                           Profilseite (generiert)
├── assets/                             Bilder des Profils (generiert)
├── scripts/generar.py                  liest die API und baut die Elemente
├── scripts/lienzo.py                   wandelt Text in Pfade um und schreibt das SVG
├── scripts/portadas.py                 Cover der Projekte und Alben
├── scripts/tecnologias.json            Technologie-Icons
├── scripts/prueba_generar.py           Tests, ohne Netzwerk
├── scripts/fuente/                     Schrift Figtree und ihre Lizenz
├── docs/                               diese Dokumentation, in 7 Sprachen
├── .github/workflows/ci.yml            Tests und Linkprüfung bei jedem Push
└── .github/workflows/actualizar.yml    aktualisiert die Zahlen jeden Sonntag
```

## Häufige Fragen

<details>
<summary><b>Sind die Zahlen echt?</b></summary>

Ja. Commits, Versionen, Daten, Sprachen und Serie stammen aus der GitHub-API vom Tag der Ausführung. Mit dem eigenen Token zählt die Summe auch private Beiträge.

</details>

<details>
<summary><b>Aktualisiert es sich von selbst?</b></summary>

Ja, jeden Sonntag, mit einem GitHub-Actions-Workflow (<code>.github/workflows/actualizar.yml</code>). Für eine Aktualisierung zwischendurch <b>Actions → Actualizar cifras → Run workflow</b> öffnen oder das Skript ausführen.

</details>

<details>
<summary><b>Warum ist der Text als Pfad gezeichnet?</b></summary>

GitHub lädt keine Schriften in einem SVG. Mit Pfaden sieht das Profil auf jedem Computer gleich aus. Screenreader nutzen den Alternativtext jedes Bildes.

</details>

<details>
<summary><b>Warum sehe ich keine Animationen?</b></summary>

Equalizer, Songtext und Fortschrittsbalken stehen still, wenn das System reduzierte Bewegung verlangt.

</details>

<details>
<summary><b>Gibt es eine Verbindung zu Spotify?</b></summary>

Nein. Das Design ist von der App inspiriert. Es verwendet weder das Logo noch die Schrift, und die Cover sind eigene Entwürfe.

</details>

## Kontakt

<div align="center">

<a href="https://matthewgaray.dev" title="Website"><img src="iconos/web.svg" alt="Website" width="52" height="52"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="https://github.com/Matthew-Garay" title="GitHub"><img src="iconos/github.svg" alt="GitHub" width="52" height="52"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="https://www.linkedin.com/in/matthewgarayperez/" title="LinkedIn"><img src="iconos/linkedin.svg" alt="LinkedIn" width="52" height="52"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="mailto:1911.garay.perez@gmail.com" title="Gmail"><img src="iconos/gmail.svg" alt="Gmail" width="52" height="52"></a>

<br>

---

<sub><b>Matthew Garay</b> &nbsp;·&nbsp; MIT-Lizenz</sub><br>
<sub>Schrift Figtree unter der <a href="../scripts/fuente/OFL.txt">SIL Open Font License</a>. Marken-Icons von <a href="https://simpleicons.org">Simple Icons</a>. Spotify ist eine Marke der Spotify AB; dieses Projekt steht in keiner Verbindung dazu.</sub>

</div>
