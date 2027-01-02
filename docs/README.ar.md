<div align="center">

<img src="iconos/logo.svg" alt="Logo MG" width="88" height="88">

# ملف Matthew Garay على GitHub

**ملفي على GitHub بتصميم يشبه تطبيق موسيقى. يقرأ سكربت Python البيانات الحقيقية من واجهة GitHub البرمجية ويرسم كل جزء بصيغة SVG: المشاريع أغانٍ، ومجالات العمل ألبومات، ونبذتي الشخصية هي كلمات الأغنية.**

<br>

[English](README.md) &nbsp;·&nbsp; [Español](README.es.md) &nbsp;·&nbsp; [Français](README.fr.md) &nbsp;·&nbsp; [Deutsch](README.de.md) &nbsp;·&nbsp; [中文](README.zh.md) &nbsp;·&nbsp; **العربية** &nbsp;·&nbsp; [हिन्दी](README.hi.md)

<br>

<p align="center">
  <a href="https://github.com/Matthew-Garay"><img src="capturas/perfil.webp" alt="عرض الملف الشخصي" width="846"></a><br>
  <sub><b>الملف الشخصي</b> · صفحة الفنان والمشاريع المميزة</sub>
</p>

<p align="center">
  <img src="capturas/proyectos.webp" alt="" width="846"><br>
  <sub><b>المشاريع</b> · الأغلفة وأحدث الإصدارات</sub>
</p>

<table>
  <tr>
    <td width="50%" align="center" valign="top"><img src="capturas/letra.webp" alt="" width="420"><br><sub><b>الكلمات</b> · النبذة سطرًا بسطر</sub></td>
    <td width="50%" align="center" valign="top"><img src="capturas/resumen.webp" alt="" width="420"><br><sub><b>ملخص السنة</b> · الإيداعات واللغات وأيام التتابع</sub></td>
  </tr>
</table>

</div>

<br>

<div dir="rtl" align="right">

## طريقة الاستخدام

<table>
  <tr>
    <td width="33%" valign="top"><b>1 · تحديث الأرقام</b><br><sub>شغّل سكربتًا واحدًا، فيعيد كتابة الصور وملف README.</sub></td>
    <td width="33%" valign="top"><b>2 · تغيير المحتوى</b><br><sub>المشاريع والألبومات والنبذة وجهات التواصل قوائم في بداية السكربت.</sub></td>
    <td width="33%" valign="top"><b>3 · إنشاء ملفك</b><br><sub>أنشئ نسخة (fork) وضع اسمك ومستودعاتك.</sub></td>
  </tr>
</table>

</div>

> [!IMPORTANT]
> لا تعدّل <code>README.md</code> يدويًا، فالسكربت يكتبه من جديد في كل مرة.

<div dir="rtl" align="right">

### 1 · تحديث الأرقام

ثبّت المكتبتين (في المرة الأولى فقط):

</div>

```powershell
git clone https://github.com/Matthew-Garay/Matthew-Garay.git
cd Matthew-Garay
python -m pip install -r requirements.txt
```

<div dir="rtl" align="right">

شغّل المولّد. يُستخدم الرمز لقراءة بياناتك فقط ولا يُحفظ:

</div>

```powershell
$env:GITHUB_TOKEN = gh auth token
python scripts/generar.py
```

<div dir="rtl" align="right">

راجع النتيجة قبل الإيداع:

</div>

```powershell
python scripts/prueba_generar.py
git diff --stat
```

<div dir="rtl" align="right">

### 2 · تغيير المحتوى

افتح <code>scripts/generar.py</code> وعدّل القسم المعلّم بعبارة <code>EDITA AQUÍ</code>.

| ماذا | أين |
| --- | --- |
| المشاريع، لكل منها تقنياته وزره. الأول هو الذي يُشغَّل؛ والخمسة الأولى تظهر في Populares والبقية في الشبكة | `PISTAS` |
| النبذة، وتظهر ككلمات أغنية | `LETRA` |
| الألبومات: واحد لكل مجال عمل مع أغانيه | `ALBUMES` |
| التقنيات كنص | `CREDITOS` |
| روابط التواصل | `CONTACTO` |
| رسم كل غلاف داخل مربع 100 × 100 | `scripts/portadas.py` |

</div>

<div dir="rtl" align="right">

### 3 · إنشاء ملفك

أنشئ نسخة (fork) وسمِّ المستودع باسم مستخدمك على GitHub. غيّر <code>USUARIO</code> و<code>NOMBRE</code> و<code>TITULAR</code> و<code>WEB</code>، واستبدل القوائم ببياناتك، وارسم شعارك في <code>scripts/portadas.py</code>.

</div>

<div dir="rtl" align="right">

## المتطلبات

<table>
  <tr>
    <td align="center" valign="top" width="56"><img src="iconos/python.svg" alt="" width="40" height="40"></td>
    <td valign="top"><b>Python 3.10 أو أحدث</b><br><sub>تحقق باستخدام <code>python --version</code>.</sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="56"><img src="iconos/clave.svg" alt="" width="40" height="40"></td>
    <td valign="top"><b>رمز GitHub</b><br><sub>يكفي رمز GitHub CLI: <code>gh auth token</code>.</sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="56"><img src="iconos/network.svg" alt="" width="40" height="40"></td>
    <td valign="top"><b>اتصال بالإنترنت</b><br><sub>لقراءة واجهة GitHub البرمجية. الاختبارات لا تحتاج إليه.</sub></td>
  </tr>
</table>

</div>

<div dir="rtl" align="right">

## بنية المشروع

</div>

```text
Matthew-Garay/
├── README.md                           صفحة الملف الشخصي (مولّدة)
├── assets/                             صور الملف الشخصي (مولّدة)
├── scripts/generar.py                  يقرأ الواجهة البرمجية ويجمع الأجزاء
├── scripts/lienzo.py                   يحوّل النص إلى مسارات ويكتب SVG
├── scripts/portadas.py                 أغلفة المشاريع والألبومات
├── scripts/tecnologias.json            أيقونات التقنيات
├── scripts/prueba_generar.py           اختبارات دون اتصال
├── scripts/fuente/                     خط Figtree ورخصته
├── docs/                               هذا التوثيق بسبع لغات
├── .github/workflows/ci.yml            اختبارات وفحص للروابط مع كل push
└── .github/workflows/actualizar.yml    يحدّث الأرقام كل يوم أحد
```

<div dir="rtl" align="right">

## الأسئلة الشائعة

<details>
<summary><b>هل الأرقام حقيقية؟</b></summary>

نعم. الإيداعات والإصدارات والتواريخ واللغات وأيام التتابع تأتي من واجهة GitHub البرمجية يوم تشغيل السكربت. وعند استخدام رمزك الخاص يشمل المجموع المساهمات الخاصة أيضًا.

</details>

<details>
<summary><b>هل يتحدّث تلقائيًا؟</b></summary>

نعم، كل يوم أحد عبر GitHub Actions (<code>.github/workflows/actualizar.yml</code>). للتحديث في أي وقت آخر افتح <b>Actions → Actualizar cifras → Run workflow</b> أو شغّل السكربت.

</details>

<details>
<summary><b>لماذا رُسم النص كمسارات؟</b></summary>

لا يحمّل GitHub الخطوط داخل ملف SVG. باستخدام المسارات يظهر الملف بالشكل نفسه على كل الأجهزة، وتستخدم قارئات الشاشة النص البديل لكل صورة.

</details>

<details>
<summary><b>لماذا لا أرى الحركات؟</b></summary>

يتوقف المعادل الصوتي والكلمات وشريط التقدم عندما يطلب نظامك تقليل الحركة.

</details>

<details>
<summary><b>هل له علاقة بـ Spotify؟</b></summary>

لا. التصميم مستوحى من تطبيقها، لكنه لا يستخدم شعارها ولا خطها، والأغلفة أصلية.

</details>

</div>

<div dir="rtl" align="right">

## التواصل

</div>

<div align="center">

<a href="https://matthewgaray.dev" title="الموقع"><img src="iconos/web.svg" alt="الموقع" width="52" height="52"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="https://github.com/Matthew-Garay" title="GitHub"><img src="iconos/github.svg" alt="GitHub" width="52" height="52"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="https://www.linkedin.com/in/matthewgarayperez/" title="LinkedIn"><img src="iconos/linkedin.svg" alt="LinkedIn" width="52" height="52"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="mailto:1911.garay.perez@gmail.com" title="Gmail"><img src="iconos/gmail.svg" alt="Gmail" width="52" height="52"></a>

<br>

---

<sub><b>Matthew Garay</b> &nbsp;·&nbsp; رخصة MIT</sub><br>
<sub>خط Figtree برخصة <a href="../scripts/fuente/OFL.txt">SIL Open Font License</a>. أيقونات العلامات من <a href="https://simpleicons.org">Simple Icons</a>. Spotify علامة تجارية لشركة Spotify AB، وهذا المشروع غير تابع لها.</sub>

</div>
