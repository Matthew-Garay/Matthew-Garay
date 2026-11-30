<!-- Generado por scripts/generar.py: edita el script, no este archivo. -->
<a href="https://github.com/Matthew-Garay?tab=repositories"><img src="assets/cabecera.svg" width="100%" alt="Matthew Garay: soporte de TI y desarrollo de software"></a>
<a href="https://github.com/Matthew-Garay?tab=repositories"><img src="assets/controles.svg" width="100%" alt="Reproducir: ver todos los repositorios"></a>

Estudio Ingeniería en Sistemas Computacionales en el TESCo y trabajo en soporte de TI desde 2021.
Casi todo lo que hay aquí salió de ese trabajo: cuando una tarea se repetía la convertía en un script,
y cuando el área de TI necesitó ordenar sus tickets y su inventario construí **Precision HelpDesk**.

**Ahora mismo:** llevando Precision HelpDesk de la prueba piloto a producción.

## Populares

<table>
<tr><th>#</th><th></th><th align="left">Título</th><th align="left">Stack</th><th align="right">Commits</th></tr>
<tr><td align="center"><img src="assets/sonando.svg" width="16" alt="Sonando"></td><td><img src="assets/portada-1.svg" width="44" alt=""></td><td><a href="https://github.com/Matthew-Garay/Precision-Truck-Parts---Help-Desk"><b>Precision HelpDesk</b></a><br><sub>Mesa de ayuda e inventario de TI, en prueba piloto en una empresa</sub></td><td><sub>React, Node.js, MySQL, Socket.IO</sub></td><td align="right">106</td></tr>
<tr><td align="center">2</td><td><img src="assets/portada-2.svg" width="44" alt=""></td><td><a href="https://github.com/Matthew-Garay/WeftScan"><b>WeftScan</b></a><br><sub>Escáner de red y auditoría de puertos para Windows</sub></td><td><sub>Python, CustomTkinter</sub></td><td align="right">28</td></tr>
<tr><td align="center">3</td><td><img src="assets/portada-3.svg" width="44" alt=""></td><td><a href="https://github.com/Matthew-Garay/resiliente-chat"><b>Resiliente Chat</b></a><br><sub>Chat efímero con cifrado de extremo a extremo</sub></td><td><sub>Node.js, WebSockets, Docker</sub></td><td align="right">5</td></tr>
<tr><td align="center">4</td><td><img src="assets/portada-4.svg" width="44" alt=""></td><td><a href="https://github.com/Matthew-Garay/qr-studio"><b>QR Studio</b></a> · <a href="https://matthew-garay.github.io/qr-studio/">demo</a><br><sub>Generador de QR con logo, patrones y degradados</sub></td><td><sub>JavaScript, HTML, CSS</sub></td><td align="right">6</td></tr>
<tr><td align="center">5</td><td><img src="assets/portada-5.svg" width="44" alt=""></td><td><a href="https://github.com/Matthew-Garay/Microsoft-Office-Installer"><b>Office Installer</b></a> · <a href="https://matthew-garay.github.io/Microsoft-Office-Installer/">demo</a><br><sub>Instala Office LTSC con un solo comando</sub></td><td><sub>PowerShell</sub></td><td align="right">12</td></tr>
<tr><td align="center">6</td><td><img src="assets/portada-6.svg" width="44" alt=""></td><td><a href="https://github.com/Matthew-Garay/MG-Toolkit"><b>MG Toolkit</b></a><br><sub>Limpieza, optimización y reparación de Windows 10/11</sub></td><td><sub>Batch</sub></td><td align="right">8</td></tr>
</table>

## Nuevo lanzamiento

<a href="https://github.com/Matthew-Garay/Adobe-Genuine-Service-AGS-Alert/releases/tag/v1.0"><img src="assets/lanzamiento.svg" width="100%" alt="Nuevo lanzamiento: Adobe AGS Alert v1.0"></a>

## Letra

<a href="https://github.com/Matthew-Garay/Precision-Truck-Parts---Help-Desk/blob/master/server/controllers/inventario-controller.js#L61-L87"><img src="assets/letra.svg" width="100%" alt="Letra: fragmento real de Precision HelpDesk que bloquea la fila del inventario con SELECT FOR UPDATE"></a>

<details>
<summary><b>De qué trata esta canción</b></summary>

Dos administradores registran a la vez una entrada del mismo insumo. Sin bloqueo, los dos leen
`stock = 10`, suman 5 y escriben 15: una de las entradas se pierde.

`SELECT … FOR UPDATE` bloquea la fila dentro de la transacción. La segunda petición espera a que la
primera haga `commit` y entonces lee 15, no 10. Cada movimiento guarda el stock anterior y el nuevo,
así que cualquier cambio del inventario se puede auditar después.

```js
await conn.beginTransaction();

const [[ins]] = await conn.query(
  "SELECT id_insumo, nombre, stock, control_serie FROM insumo WHERE id_insumo = ? FOR UPDATE", [id_insumo]
);
if (!ins) {
  await conn.rollback();
  return res.status(404).json({ error: "Insumo no encontrado" });
}

const stock_anterior = ins.stock ?? 0;
const stock_nuevo    = stock_anterior + cantidad;
await conn.query("UPDATE insumo SET stock = ? WHERE id_insumo = ?", [stock_nuevo, id_insumo]);

const id_movimiento = await MovimientoInventario.registrar(conn, {
  id_insumo, tipo: "Entrada", cantidad, stock_anterior, stock_nuevo, id_empleado: idAdmin, /* … */
});

await conn.commit();
```

[Ver en el repositorio](https://github.com/Matthew-Garay/Precision-Truck-Parts---Help-Desk/blob/master/server/controllers/inventario-controller.js#L61-L87) · 106 commits, con pruebas contra MySQL en CI

</details>

## Discografía

<table>
<tr><td width="33%" valign="top"><a href="https://github.com/Matthew-Garay/MG-Toolkit"><img src="assets/album-1.svg" width="100%" alt="Álbum Mantenimiento"></a><br><b>Mantenimiento</b><br><sub>Álbum • 5 canciones</sub><details><summary><sub>Ver canciones</sub></summary><ol><li>Diagnóstico de fallas de hardware y software</li><li>Mantenimiento preventivo</li><li>Cambio de RAM, SSD y discos</li><li>Respaldo y recuperación de datos</li><li>Reparación de Windows</li></ol></details></td><td width="33%" valign="top"><a href="https://github.com/Matthew-Garay/Microsoft-Office-Installer"><img src="assets/album-2.svg" width="100%" alt="Álbum Soporte técnico"></a><br><b>Soporte técnico</b><br><sub>Álbum • 5 canciones</sub><details><summary><sub>Ver canciones</sub></summary><ol><li>Mesa de ayuda y atención a usuarios</li><li>Instalación de Windows, Office y controladores</li><li>Impresoras láser y térmicas</li><li>Despliegue con PowerShell</li><li>Alta de equipos nuevos</li></ol></details></td><td width="33%" valign="top"><a href="https://github.com/Matthew-Garay/Precision-Truck-Parts---Help-Desk"><img src="assets/album-3.svg" width="100%" alt="Álbum Programación"></a><br><b>Programación</b><br><sub>Álbum • 5 canciones</sub><details><summary><sub>Ver canciones</sub></summary><ol><li>Aplicaciones web con React y Vite</li><li>APIs REST con Node.js y Express</li><li>Autenticación JWT y permisos por rol</li><li>Tiempo real con Socket.IO</li><li>Escritorio con Python</li></ol></details></td></tr>
<tr><td width="33%" valign="top"><a href="https://github.com/Matthew-Garay/Precision-Truck-Parts---Help-Desk"><img src="assets/album-4.svg" width="100%" alt="Álbum Bases de datos"></a><br><b>Bases de datos</b><br><sub>Álbum • 5 canciones</sub><details><summary><sub>Ver canciones</sub></summary><ol><li>Modelado entidad-relación</li><li>Normalización a tercera forma normal</li><li>MySQL y SQL Server</li><li>Transacciones y bloqueo de filas</li><li>Reportes con Power BI</li></ol></details></td><td width="33%" valign="top"><a href="https://github.com/Matthew-Garay/Redtech"><img src="assets/album-5.svg" width="100%" alt="Álbum Redes"></a><br><b>Redes</b><br><sub>Álbum • 5 canciones</sub><details><summary><sub>Ver canciones</sub></summary><ol><li>Cableado estructurado</li><li>Segmentación con VLAN</li><li>Subneteo VLSM</li><li>Topologías en Cisco Packet Tracer</li><li>Diagnóstico de conectividad</li></ol></details></td><td width="33%" valign="top"><a href="https://github.com/Matthew-Garay/WeftScan"><img src="assets/album-6.svg" width="100%" alt="Álbum Seguridad"></a><br><b>Seguridad</b><br><sub>Álbum • 5 canciones</sub><details><summary><sub>Ver canciones</sub></summary><ol><li>Escaneo de puertos y hosts</li><li>Cifrado RSA y Diffie-Hellman</li><li>Control de acceso por rol</li><li>Respaldos automatizados</li><li>Parches y servicios innecesarios</li></ol></details></td></tr>
</table>

## Acerca de

Diagnostico y reparo equipos, atiendo usuarios, configuro impresoras y reviso redes locales. De ahí
salieron [MG Toolkit](https://github.com/Matthew-Garay/MG-Toolkit) para el mantenimiento de Windows,
[Office Installer](https://github.com/Matthew-Garay/Microsoft-Office-Installer) para instalar Office con un comando y
[WeftScan](https://github.com/Matthew-Garay/WeftScan) para saber qué hay conectado a una red y qué puertos tiene abiertos.

En el desarrollo me interesa lo que pasa cuando varias personas usan el mismo sistema a la vez:
transacciones, bloqueos, tiempo real y permisos. Precision HelpDesk es donde más lo he trabajado.

## Créditos

**Uso a diario**<br>
JavaScript, React, Node.js, Express, MySQL, PowerShell, Python, Git

**En mis proyectos**<br>
TypeScript, Socket.IO, Tailwind CSS, Vite, PHP, Batch, Docker, Rust, Flutter

**En la universidad**<br>
Java, C, R, Prolog, SQL Server

**Infraestructura y redes**<br>
Windows, Windows Server, Linux, Cisco Packet Tracer, VLAN, subneteo VLSM

<img src="assets/resumen.svg" width="100%" alt="Tu año en GitHub: 739 commits y 763 contribuciones">

## Contacto

[LinkedIn](https://www.linkedin.com/in/matthewgarayperez/) · [Todos los repositorios](https://github.com/Matthew-Garay?tab=repositories)

<a href="https://github.com/Matthew-Garay/Precision-Truck-Parts---Help-Desk"><img src="assets/barra.svg" width="100%" alt="Reproduciendo: Precision HelpDesk"></a>
