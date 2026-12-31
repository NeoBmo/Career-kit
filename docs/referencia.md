# Referencia

El detalle de los comandos, el formato de `cv.json` y la estructura del repo. Si sólo
quieres tu hoja de vida, empieza por la [guía paso a paso](guia.md).

## Comandos

Hace falta Python 3, sin librerías extra, y Docker o XeLaTeX. Si hay XeLaTeX se usa ese;
si no, `build.sh` compila dentro de la imagen de TeX Live fijada en
`scripts/texlive-image.txt`, sin red. La comprobación ATS necesita además `pdftotext`
(poppler-utils).

Los comandos se lanzan desde la raíz del repo y con `-m`. En macOS y Linux escribe
`python3` donde aquí dice `py`.

| Comando | Qué hace |
|---|---|
| `bash scripts/build.sh content/<persona>` | Genera los `.tex` y compila los PDF en `builds/<persona>/out/`. Sin argumento usa `content/example` |
| `py -m scripts.render content/<persona>` | Valida el `cv.json` y genera sólo los `.tex`, en `builds/<persona>/` |
| `py -m scripts.check_all content/<persona>` | Comprueba el ATS de cada PDF ya compilado en `builds/<persona>/out/`: texto, keywords y orden de las secciones. Sale con 1 si alguno falla |
| `py -m scripts.cli` | Menú: generar tus hojas de vida o adaptar una a una vacante |
| `py -m scripts.generate_cv content/example --variant es/software-developer --job-file vacante.txt` | Adapta esa variante a la vacante y escribe `builds/example/cv-es-software-developer-vacante.tex` y su `.proposal.json` |
| `py -m scripts.ats_check <pdf> --lang es --keywords "React,SQL"` | Comprueba un solo PDF: texto legible, keywords y orden de las secciones (títulos de `lang/es.tex`). Con `--sections "A,B"` das los títulos a mano |
| `py -m unittest discover -s tests` | Corre los tests |
| `py -m scripts.privacy_check` | Busca correos y teléfonos reales en los archivos que git versiona |

## Adaptar a una vacante

- Es opcional y usa Groq. Para activarla copia `.env.example` a `.env` y pon tu
  `GROQ_API_KEY`.
- Antes de enviar nada, muestra un aviso y pide confirmar con `s`. Con `--yes` acepta
  sin preguntar, y sin terminal y sin `--yes` no envía nada.
- Si no aceptas, no hay clave o Groq falla, adapta en local, sin salir de tu equipo.
  Si Groq falla, lo marca como `FALLBACK` en la propuesta JSON y en la consola, nunca
  en el PDF.
- Puedes dar la vacante con `--job-description "texto"` en lugar de `--job-file`.
- El comando escribe el `.tex` y la propuesta. Para el PDF:
  `bash scripts/build.sh builds/<persona>/cv-es-software-developer-vacante.tex`, que lo
  deja en `builds/<persona>/out/`.

## Formato de `cv.json`

Un fragmento de `content/example/cv.json`:

```json
{
  "person": {
    "name": "Alex Rivera",
    "location": {"es": "Medellín, Colombia", "en": "Medellín, Colombia"},
    "phone": "+00 000 000 0000",
    "email": "alex@example.com"
  },
  "experience": [
    {
      "role": {"es": "Desarrolladora de Software", "en": "Software Developer"},
      "organization": "Freelance",
      "start": "2023",
      "end": null,
      "highlights": {
        "es": ["Una tienda de ropa perdía pedidos porque los gestionaba por chat; ..."],
        "en": ["A clothing store was losing orders because it handled them over chat; ..."]
      }
    }
  ],
  "variants": [
    {"lang": "es", "profile": "software-developer"},
    {"lang": "en", "profile": "software-developer"}
  ]
}
```

Cada elemento de `variants` es un PDF: un idioma (`es` o `en`) y un perfil de
`profiles`. El significado de cada campo, en lenguaje llano, está en la
[guía](guia.md#qué-significa-cada-campo).

### Reglas

- Campos de primer nivel obligatorios: `person`, `profiles`, `experience`, `skills`,
  `education` y `variants`. `more` (el pie «Conoce más») es opcional: sin él no sale el
  pie. Con `more`, `label` y `url` son obligatorios.
- `experience`, `skills` y `education` pueden ser listas vacías (`[]`): la sección no se
  imprime. Cada entrada de `education` necesita `details`.
- Los nombres de `lang` y de perfil sólo admiten `^[a-z0-9-]+$`.
- Un texto traducible es una cadena (vale para todos los idiomas) o un objeto
  `{"es": "...", "en": "..."}`. Lo mismo para las listas de `highlights` y `keywords`.
  Si una variante usa un idioma, todo objeto traducible que use debe tenerlo.
- `start` y `end` son texto o `null`. `end: null` se muestra como «Presente». Con
  `start: null` sólo se muestra el fin; con los dos en `null`, sale «Presente».
- `subtitle` es opcional en `experience` y `education`.
- `experience[].highlights` debe tener al menos un logro por idioma, y `variants` al
  menos una variante.
- El validador junta todos los errores y dice la ruta exacta del campo, por ejemplo
  `experience[0].highlights.en: falta el texto en 'en' (variante en/software-developer)`.
- No hace falta escapar `&`, `%`, `$`, `#`, `_` ni otros caracteres especiales de
  LaTeX: el renderizador lo hace.
- Las `keywords` de un perfil se buscan en el texto del PDF: si falta una, la
  comprobación ATS falla. También falla si los títulos de sección no salen en su orden
  (Perfil, Experiencia, Habilidades, Educación; las secciones vacías no cuentan).
- Cada idioma necesita su `lang/<idioma>.tex` (hoy `es` y `en`).

## Estructura del repo

```
content/example/    cv.json de la persona ficticia
content/private/    tu hoja de vida real en local; es la única carpeta que git ignora
docs/               guia.md (paso a paso), hoja-de-vida-colombia.md y referencia.md
lang/               es.tex y en.tex: etiquetas de la plantilla («Experiencia», «Presente»)
styles/             modern.tex: tipografía, color y espaciado
scripts/            render, build.sh, check_all, ats_check, generate_cv, cli, privacy_check
prompts/            prompt de sistema y plantilla del prompt de usuario para Groq
schemas/            esquema de la respuesta esperada de Groq
tests/              tests de unittest
assets/             banner.svg, preview-es.png y fonts/ (Liberation Sans)
specs/              spec, plan y tareas de cada etapa
.github/workflows/  ci.yml: tests, privacidad, copia-publica, compilación y ATS
Makefile            atajos: make build PERSON=content/<persona>, make list, make clean
.env.example        plantilla de variables de Groq
builds/             salida generada (ignorada por git)
```
