<p align="center">
  <img src="assets/banner.svg" width="100%" alt="Career Kit. A la izquierda, una vacante de Frontend; a la derecha, una hoja de vida con la experiencia en React arriba. La vacante cambia a Datos y, en la misma hoja, la experiencia en SQL sube al primer lugar.">
</p>

# Career Kit

**Tu historia es una. Lo que cada vacante necesita leer primero, no.**

Career Kit guarda tu hoja de vida en un solo archivo y de ahí saca un PDF por idioma y
por perfil. Si le das una vacante, pone delante la experiencia que tiene que ver con
ella. Es gratis, de código abierto y está en español.

<p align="center">
  <img src="assets/preview-es.png" width="560" alt="Primera página de la hoja de vida de ejemplo: nombre y cargo, y las secciones Perfil, Experiencia, Habilidades y Educación en una sola columna">
</p>

*La hoja de vida de Alex Rivera, una persona ficticia. Es un PDF real, hecho con los
datos de [`content/example`](content/example/cv.json).*

## Por qué existe

Lo hice para mí. Quería una hoja de vida que partiera de mi perfil y se adaptara a cada
propuesta de trabajo, sin rehacer el diseño a mano cada vez.

Después quise compartirlo y apareció otro problema: para usarlo hay que saber qué es
GitHub. Quien busca trabajo no tiene por qué aprender eso. Por eso el proyecto sigue.

## Cómo funciona

1. Escribes tus datos una vez, en `cv.json`.
2. Career Kit los revisa y te dice qué campo falta o está mal.
3. LaTeX, un sistema para componer documentos, los convierte en PDF.
4. Un programa lee ese PDF como lo haría un ATS, el filtro automático que usan algunas
   empresas, y avisa si alguna palabra clave no se puede leer.

Con una vacante hay un paso más: compara lo que pide con lo que ya escribiste, cambia el
orden y añade al resumen lo que coincide. También puede dejar fuera experiencias sin
relación; cuando lo hace, te dice cuáles.

## Decisiones que tomé

**Los datos y el diseño no se mezclan.** Corregir una fecha en `cv.json` la corrige en
todas las versiones.

**La IA es opcional y no puede añadir empleos.** Responde con el orden de experiencias
que ya existen; si señala una que no está, la respuesta se descarta. Sí redacta el
resumen, y por eso hay que leerlo antes de enviarlo.

**Tus datos de contacto no van a la IA.** Antes de enviar algo te muestra un aviso y pide
permiso. Si dices que no, la adaptación se hace en tu equipo.

**Un PDF bonito que nadie puede leer no sirve.** Por eso cada cambio en GitHub vuelve a
crear los PDF de ejemplo y comprueba su texto.

## En qué va

Actualizado el 2026-12-31.

| Etapa | Estado | Qué hace |
|---|---|---|
| **1. Crear** | Funciona | Una fuente, varios PDF, comprobación ATS y adaptación a una vacante |
| **2. Buscar** | Planificada, sin código | Reúne vacantes de portales que lo permiten, explica cuánto encajan conmigo y las deja en Notion. Prepara la hoja de vida y la carta; yo reviso y me postulo |
| **3. Compartir** | Planificada, sin código | Una página donde cualquiera llena un formulario y descarga su PDF, sin GitHub y sin crear una cuenta |

El orden es a propósito: primero tiene que servirme a mí. Los planes están escritos por
tareas: [buscar](specs/002-job-finder/spec.md) y [compartir](specs/003-public-form/spec.md).

**Qué no prometo.** Que consigas trabajo, ni que pases todos los filtros. La comprobación
dice si el texto se puede leer; cada empresa usa un sistema distinto.

## Pruébalo

**Desde el navegador, sin instalar nada.** La [guía paso a paso](docs/guia.md) está
escrita para quien no programa. Necesitas una cuenta de GitHub.

> [!WARNING]
> Tu copia tiene que ser **privada**. Una hoja de vida lleva tu teléfono y tu correo, y
> en una copia pública los puede ver cualquiera.

### En tu equipo

Necesitas Python 3 y Docker, o XeLaTeX en lugar de Docker. Desde la raíz del repo:

```bash
bash scripts/build.sh
```

Crea los PDF de ejemplo en `builds/example/out/`. La primera vez tarda más, porque
descarga LaTeX. Para la tuya, copia `content/example` a `content/private`, que git
ignora, edita el `cv.json` y ejecuta:

```bash
bash scripts/build.sh content/private
```

| Quiero | Está en |
|---|---|
| Adaptar mi hoja de vida a una vacante | [Referencia: adaptar](docs/referencia.md#adaptar-a-una-vacante) |
| Saber qué va en cada campo | [Guía: campos](docs/guia.md#qué-significa-cada-campo) |
| Decidir qué datos poner y cuáles no en Colombia | [Hoja de vida para Colombia](docs/hoja-de-vida-colombia.md) |
| Ver todos los comandos y la estructura | [Referencia](docs/referencia.md) |

<details>
<summary>Qué pasa con tus datos</summary>

- Sólo `content/private/` queda fuera de git (`.gitignore`). Cualquier otra carpeta de
  `content/` se versiona, así que si guardas tu hoja de vida ahí, la copia del
  repositorio debe ser privada. Cuándo usar cada carpeta:
  [guía](docs/guia.md#si-prefieres-no-subir-tu-hoja-de-vida).
- La CI compila cada `content/*/` con un `cv.json`, salvo `private`. Una carpeta con
  ese nombre no genera PDF en GitHub.
- En una copia de la plantilla, el job `copia-publica` de la CI falla en rojo si la
  copia es pública. No bloquea la compilación de los PDF: es un aviso.
- Tu `.env` con la clave de Groq también está ignorado por git.
- **A Groq se envía** (sólo si aceptas): el título, el resumen y las keywords del perfil;
  de cada experiencia, el cargo, la organización, las fechas y los logros; las
  habilidades; y el texto de la vacante.
- **A Groq no se envía:** tu nombre, tu teléfono, tu correo ni tu ubicación.

</details>

## Mejóralo

Si te trabas en un paso, [cuéntalo en un issue](https://github.com/NeoBmo/Career-kit/issues)
sin pegar tus datos: saber dónde se atasca alguien es lo que más ayuda ahora. Para
proponer código, lee [cómo contribuir](CONTRIBUTING.md).

---

Tipografía Liberation Sans (SIL OFL 1.1) · [Licencia MIT](LICENSE) · Hecho por Luis Rodríguez · [neobmo.github.io](https://neobmo.github.io)
