<div align="center">

<img src="iconos/logo.svg" alt="Logo MG" width="88" height="88">

# Matthew Garay 的 GitHub 主页

**我的 GitHub 主页，设计成音乐应用的样子。一个 Python 脚本从 GitHub API 读取真实数据，并把每个部分绘制成 SVG：项目是歌曲，工作领域是专辑，个人简介是歌词。**

<br>

[English](README.md) &nbsp;·&nbsp; [Español](README.es.md) &nbsp;·&nbsp; [Français](README.fr.md) &nbsp;·&nbsp; [Deutsch](README.de.md) &nbsp;·&nbsp; **中文** &nbsp;·&nbsp; [العربية](README.ar.md) &nbsp;·&nbsp; [हिन्दी](README.hi.md)

<br>

<p align="center">
  <a href="https://github.com/Matthew-Garay"><img src="capturas/perfil.webp" alt="查看主页" width="846"></a><br>
  <sub><b>主页</b> · 艺人页面与精选项目</sub>
</p>

<p align="center">
  <img src="capturas/proyectos.webp" alt="" width="846"><br>
  <sub><b>项目</b> · 封面与最新版本</sub>
</p>

<table>
  <tr>
    <td width="50%" align="center" valign="top"><img src="capturas/letra.webp" alt="" width="420"><br><sub><b>歌词</b> · 逐行显示的个人简介</sub></td>
    <td width="50%" align="center" valign="top"><img src="capturas/resumen.webp" alt="" width="420"><br><sub><b>年度总结</b> · 提交、语言与连续天数</sub></td>
  </tr>
</table>

</div>

<br>

## 使用方法

<table>
  <tr>
    <td width="33%" valign="top"><b>1 · 更新数据</b><br><sub>运行一个脚本，它会重写图片和 README。</sub></td>
    <td width="33%" valign="top"><b>2 · 修改内容</b><br><sub>项目、专辑、简介和联系方式都是脚本开头的列表。</sub></td>
    <td width="33%" valign="top"><b>3 · 制作你自己的主页</b><br><sub>Fork 本仓库，换成你的名字和仓库。</sub></td>
  </tr>
</table>

> [!IMPORTANT]
> 请不要手动编辑 <code>README.md</code>，脚本每次都会重新生成它。

### 1 · 更新数据

安装两个依赖库（仅第一次需要）：

```powershell
git clone https://github.com/Matthew-Garay/Matthew-Garay.git
cd Matthew-Garay
python -m pip install -r requirements.txt
```

运行生成脚本。令牌只用于读取你的数据，不会被保存：

```powershell
$env:GITHUB_TOKEN = gh auth token
python scripts/generar.py
```

提交之前先检查结果：

```powershell
python scripts/prueba_generar.py
git diff --stat
```

### 2 · 修改内容

打开 <code>scripts/generar.py</code>，编辑标有 <code>EDITA AQUÍ</code> 的部分。

| 内容 | 位置 |
| --- | --- |
| 项目，各有技术标签和按钮。第一个正在播放；前五个显示在 Populares，其余显示在网格中 | `PISTAS` |
| 个人简介，以歌词形式显示 | `LETRA` |
| 专辑：每个工作领域一张，包含歌曲 | `ALBUMES` |
| 技术栈（文字） | `CREDITOS` |
| 联系方式链接 | `CONTACTO` |
| 每张封面的图案，画在 100 × 100 的方框内 | `scripts/portadas.py` |

### 3 · 制作你自己的主页

Fork 本仓库，并把仓库名改成你的 GitHub 用户名。修改 <code>USUARIO</code>、<code>NOMBRE</code>、<code>TITULAR</code> 和 <code>WEB</code>，用你的数据替换各个列表，并在 <code>scripts/portadas.py</code> 中绘制你的徽标。

## 系统要求

<table>
  <tr>
    <td align="center" valign="top" width="56"><img src="iconos/python.svg" alt="" width="40" height="40"></td>
    <td valign="top"><b>Python 3.10 或更高版本</b><br><sub>用 <code>python --version</code> 检查。</sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="56"><img src="iconos/clave.svg" alt="" width="40" height="40"></td>
    <td valign="top"><b>GitHub 令牌</b><br><sub>GitHub CLI 的令牌即可：<code>gh auth token</code>。</sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="56"><img src="iconos/network.svg" alt="" width="40" height="40"></td>
    <td valign="top"><b>互联网连接</b><br><sub>用于读取 GitHub API。测试不需要联网。</sub></td>
  </tr>
</table>

## 项目结构

```text
Matthew-Garay/
├── README.md                           主页（自动生成）
├── assets/                             主页图片（自动生成）
├── scripts/generar.py                  读取 API 并组装各部分
├── scripts/lienzo.py                   把文字转换为路径并写出 SVG
├── scripts/portadas.py                 项目和专辑的封面
├── scripts/tecnologias.json            技术图标
├── scripts/prueba_generar.py           测试，无需联网
├── scripts/fuente/                     Figtree 字体及其许可证
├── docs/                               本文档，共 7 种语言
├── .github/workflows/ci.yml            每次推送时运行测试并检查链接
└── .github/workflows/actualizar.yml    每周日更新数据
```

## 常见问题

<details>
<summary><b>数据是真实的吗？</b></summary>

是的。提交数、版本、日期、语言和连续天数都来自脚本运行当天的 GitHub API。使用你自己的令牌时，总数也包含私有贡献。

</details>

<details>
<summary><b>会自动更新吗？</b></summary>

会。GitHub Actions 工作流（<code>.github/workflows/actualizar.yml</code>）每周日自动更新。想随时更新，请打开 <b>Actions → Actualizar cifras → Run workflow</b>，或运行脚本。

</details>

<details>
<summary><b>为什么文字被画成路径？</b></summary>

GitHub 不会加载 SVG 内的字体。使用路径后，主页在所有电脑上看起来都一样。屏幕阅读器会读取每张图片的替代文本。

</details>

<details>
<summary><b>为什么看不到动画？</b></summary>

当系统要求减少动态效果时，均衡器、歌词和进度条会停止。

</details>

<details>
<summary><b>与 Spotify 有关系吗？</b></summary>

没有。设计灵感来自它的应用，但没有使用它的徽标或字体，封面均为原创。

</details>

## 联系方式

<div align="center">

<a href="https://matthewgaray.dev" title="网站"><img src="iconos/web.svg" alt="网站" width="52" height="52"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="https://github.com/Matthew-Garay" title="GitHub"><img src="iconos/github.svg" alt="GitHub" width="52" height="52"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="https://www.linkedin.com/in/matthewgarayperez/" title="LinkedIn"><img src="iconos/linkedin.svg" alt="LinkedIn" width="52" height="52"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="mailto:1911.garay.perez@gmail.com" title="Gmail"><img src="iconos/gmail.svg" alt="Gmail" width="52" height="52"></a>

<br>

---

<sub><b>Matthew Garay</b> &nbsp;·&nbsp; MIT 许可证</sub><br>
<sub>Figtree 字体采用 <a href="../scripts/fuente/OFL.txt">SIL Open Font License</a>。品牌图标来自 <a href="https://simpleicons.org">Simple Icons</a>。Spotify 是 Spotify AB 的商标，本项目与其无关。</sub>

</div>
