<div align="center">

<img src="iconos/logo.svg" alt="Logo MG" width="88" height="88">

# Matthew Garay की GitHub प्रोफ़ाइल

**मेरी GitHub प्रोफ़ाइल, एक म्यूज़िक ऐप के डिज़ाइन में। एक Python स्क्रिप्ट GitHub API से असली डेटा पढ़ती है और हर हिस्से को SVG में बनाती है: प्रोजेक्ट गाने हैं, काम के क्षेत्र एल्बम हैं और मेरा परिचय गीत के बोल है।**

<br>

[English](README.md) &nbsp;·&nbsp; [Español](README.es.md) &nbsp;·&nbsp; [Français](README.fr.md) &nbsp;·&nbsp; [Deutsch](README.de.md) &nbsp;·&nbsp; [中文](README.zh.md) &nbsp;·&nbsp; [العربية](README.ar.md) &nbsp;·&nbsp; **हिन्दी**

<br>

<p align="center">
  <a href="https://github.com/Matthew-Garay"><img src="capturas/perfil.webp" alt="प्रोफ़ाइल देखें" width="846"></a><br>
  <sub><b>प्रोफ़ाइल</b> · कलाकार पेज और चुने हुए प्रोजेक्ट</sub>
</p>

<p align="center">
  <img src="capturas/proyectos.webp" alt="" width="846"><br>
  <sub><b>प्रोजेक्ट</b> · कवर और नए रिलीज़</sub>
</p>

<table>
  <tr>
    <td width="50%" align="center" valign="top"><img src="capturas/letra.webp" alt="" width="420"><br><sub><b>बोल</b> · परिचय, एक-एक पंक्ति</sub></td>
    <td width="50%" align="center" valign="top"><img src="capturas/resumen.webp" alt="" width="420"><br><sub><b>साल का सारांश</b> · कमिट, भाषाएँ और लगातार दिन</sub></td>
  </tr>
</table>

</div>

<br>

## कैसे इस्तेमाल करें

<table>
  <tr>
    <td width="33%" valign="top"><b>1 · आँकड़े अपडेट करें</b><br><sub>एक स्क्रिप्ट चलाएँ। वह इमेज और README दोबारा लिखती है।</sub></td>
    <td width="33%" valign="top"><b>2 · सामग्री बदलें</b><br><sub>प्रोजेक्ट, एल्बम, परिचय और संपर्क स्क्रिप्ट की शुरुआत में सूचियों में हैं।</sub></td>
    <td width="33%" valign="top"><b>3 · अपनी प्रोफ़ाइल बनाएँ</b><br><sub>Fork करें, अपना नाम और अपनी रिपॉज़िटरी डालें।</sub></td>
  </tr>
</table>

> [!IMPORTANT]
> <code>README.md</code> को हाथ से न बदलें। स्क्रिप्ट उसे हर बार दोबारा लिखती है।

### 1 · आँकड़े अपडेट करें

दोनों लाइब्रेरी इंस्टॉल करें (सिर्फ़ पहली बार):

```powershell
git clone https://github.com/Matthew-Garay/Matthew-Garay.git
cd Matthew-Garay
python -m pip install -r requirements.txt
```

जनरेटर चलाएँ। टोकन सिर्फ़ आपका डेटा पढ़ने के लिए है और सहेजा नहीं जाता:

```powershell
$env:GITHUB_TOKEN = gh auth token
python scripts/generar.py
```

कमिट करने से पहले नतीजा जाँचें:

```powershell
python scripts/prueba_generar.py
git diff --stat
```

### 2 · सामग्री बदलें

<code>scripts/generar.py</code> खोलें और <code>EDITA AQUÍ</code> वाला हिस्सा बदलें।

| क्या | कहाँ |
| --- | --- |
| प्रोजेक्ट, हर एक अपनी तकनीकों और बटन के साथ। पहला चल रहा है; पहले पाँच Populares में और बाकी ग्रिड में दिखते हैं | `PISTAS` |
| परिचय, जो बोल की तरह दिखता है | `LETRA` |
| एल्बम: हर क्षेत्र के लिए एक, गानों के साथ | `ALBUMES` |
| तकनीकें, टेक्स्ट में | `CREDITOS` |
| संपर्क के लिंक | `CONTACTO` |
| हर कवर का चित्र, 100 × 100 के बॉक्स में | `scripts/portadas.py` |

### 3 · अपनी प्रोफ़ाइल बनाएँ

Fork करें और रिपॉज़िटरी का नाम अपने GitHub यूज़रनेम जैसा रखें। <code>USUARIO</code>, <code>NOMBRE</code>, <code>TITULAR</code> और <code>WEB</code> बदलें, सूचियों में अपना डेटा डालें और <code>scripts/portadas.py</code> में अपना लोगो बनाएँ।

## सिस्टम आवश्यकताएँ

<table>
  <tr>
    <td align="center" valign="top" width="56"><img src="iconos/python.svg" alt="" width="40" height="40"></td>
    <td valign="top"><b>Python 3.10 या नया</b><br><sub><code>python --version</code> से जाँचें।</sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="56"><img src="iconos/clave.svg" alt="" width="40" height="40"></td>
    <td valign="top"><b>GitHub टोकन</b><br><sub>GitHub CLI वाला टोकन काफ़ी है: <code>gh auth token</code>.</sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="56"><img src="iconos/network.svg" alt="" width="40" height="40"></td>
    <td valign="top"><b>इंटरनेट कनेक्शन</b><br><sub>GitHub API पढ़ने के लिए। टेस्ट को इसकी ज़रूरत नहीं।</sub></td>
  </tr>
</table>

## प्रोजेक्ट संरचना

```text
Matthew-Garay/
├── README.md                           प्रोफ़ाइल पेज (अपने-आप बना)
├── assets/                             प्रोफ़ाइल की इमेज (अपने-आप बनीं)
├── scripts/generar.py                  API पढ़ता है और हिस्से जोड़ता है
├── scripts/lienzo.py                   टेक्स्ट को पाथ में बदलता है और SVG लिखता है
├── scripts/portadas.py                 प्रोजेक्ट और एल्बम के कवर
├── scripts/tecnologias.json            तकनीकों के आइकन
├── scripts/prueba_generar.py           टेस्ट, बिना नेटवर्क के
├── scripts/fuente/                     Figtree फ़ॉन्ट और उसका लाइसेंस
├── docs/                               यह दस्तावेज़, 7 भाषाओं में
├── .github/workflows/ci.yml            हर push पर टेस्ट और लिंक की जाँच
└── .github/workflows/actualizar.yml    हर रविवार आँकड़े अपडेट करता है
```

## अक्सर पूछे जाने वाले प्रश्न

<details>
<summary><b>क्या आँकड़े असली हैं?</b></summary>

हाँ। कमिट, संस्करण, तारीखें, भाषाएँ और लगातार दिन स्क्रिप्ट चलने वाले दिन GitHub API से आते हैं। अपने टोकन के साथ कुल संख्या में निजी योगदान भी गिने जाते हैं।

</details>

<details>
<summary><b>क्या यह अपने-आप अपडेट होती है?</b></summary>

हाँ, हर रविवार, GitHub Actions वर्कफ़्लो (<code>.github/workflows/actualizar.yml</code>) से। किसी और समय अपडेट करने के लिए <b>Actions → Actualizar cifras → Run workflow</b> खोलें या स्क्रिप्ट चलाएँ।

</details>

<details>
<summary><b>टेक्स्ट पाथ के रूप में क्यों बना है?</b></summary>

GitHub SVG के अंदर फ़ॉन्ट लोड नहीं करता। पाथ से प्रोफ़ाइल हर कंप्यूटर पर एक जैसी दिखती है। स्क्रीन रीडर हर इमेज का वैकल्पिक टेक्स्ट पढ़ते हैं।

</details>

<details>
<summary><b>मुझे एनिमेशन क्यों नहीं दिखते?</b></summary>

जब आपका सिस्टम कम मोशन माँगता है, तब इक्वलाइज़र, बोल और प्रगति पट्टी रुक जाते हैं।

</details>

<details>
<summary><b>क्या इसका Spotify से संबंध है?</b></summary>

नहीं। डिज़ाइन उसके ऐप से प्रेरित है। इसमें उसका लोगो या फ़ॉन्ट नहीं है, और कवर मौलिक हैं।

</details>

## संपर्क

<div align="center">

<a href="https://matthewgaray.dev" title="वेबसाइट"><img src="iconos/web.svg" alt="वेबसाइट" width="52" height="52"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="https://github.com/Matthew-Garay" title="GitHub"><img src="iconos/github.svg" alt="GitHub" width="52" height="52"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="https://www.linkedin.com/in/matthewgarayperez/" title="LinkedIn"><img src="iconos/linkedin.svg" alt="LinkedIn" width="52" height="52"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="mailto:1911.garay.perez@gmail.com" title="Gmail"><img src="iconos/gmail.svg" alt="Gmail" width="52" height="52"></a>

<br>

---

<sub><b>Matthew Garay</b> &nbsp;·&nbsp; MIT लाइसेंस</sub><br>
<sub>Figtree फ़ॉन्ट <a href="../scripts/fuente/OFL.txt">SIL Open Font License</a> के तहत। ब्रांड आइकन <a href="https://simpleicons.org">Simple Icons</a> से। Spotify, Spotify AB का ट्रेडमार्क है; यह प्रोजेक्ट उससे संबद्ध नहीं है।</sub>

</div>
