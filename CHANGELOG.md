# Changelog

Cambios importantes del perfil. El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## 2027-01-02

### Añadido

- Cada proyecto muestra su descripción completa, sus tecnologías y un botón propio: Probar, Descargar, Página o Código.
- Cuadrícula «Más proyectos» con portadas grandes y enlace a todos los repositorios.
- «Últimos lanzamientos»: las seis versiones más recientes, que se renuevan solas cada domingo.
- Price Desk en la lista de proyectos.

### Cambiado

- El logo MG ocupa el lugar de la «M» en la barra superior.
- Populares muestra los cinco proyectos destacados.

## 2027-01-01

### Añadido

- Las cifras se actualizan solas cada domingo con GitHub Actions (`.github/workflows/actualizar.yml`).

### Cambiado

- Filas más altas: ya no quedan rayas entre piezas en el teléfono.

## 2026-12-31

### Añadido

- Diseño nuevo de una sola ventana: barra superior, página de artista, Populares, Discografía, Letra, Créditos, resumen del año, Contacto y reproductor.
- Página web [matthewgaray.dev](https://matthewgaray.dev) en Contacto.
- Supportly, Rutas CDMX, Price Signal y Museo 3D en la lista de proyectos.
- Una portada propia para cada proyecto y cada álbum (`scripts/portadas.py`).
- Documentación en siete idiomas (`docs/`) y prueba del generador sin red.

### Cambiado

- El texto se dibuja como trazos con Figtree: el perfil se ve igual en todos los equipos.
- El generador también escribe `README.md`, así la lista y las imágenes no se desfasan.
- La versión de cada proyecto es la marcada como más reciente en GitHub, y las fechas usan la hora de la Ciudad de México.

### Quitado

- Textos de «Estudiante», «TESCo» y «Disponible para prácticas».
- Doce imágenes que ya no usaba el README.
