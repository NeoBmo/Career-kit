# Plan: buscador de vacantes personal

```mermaid
flowchart LR
  A[Get on Board<br>y Remotive] --> C[Compatibilidad]
  B[Vacante pegada<br>a mano] --> C
  C --> D[Lista en Notion]
  D -->|Me interesa| E[Hoja de vida<br>y carta]
  E --> F[La persona revisa<br>y se postula]
```

## Decisiones

- **API públicas antes que Apify.** Apify tiene Actors de terceros para Computrabajo y
  Magneto, pero usarlos no cambia lo que prohíben esos portales, y cobran por uso. Las
  dos API elegidas son gratis y no piden clave. Apify vuelve a la mesa si aparece una
  fuente que lo permita y no tenga API.
- **Python sin dependencias**, con `urllib`, como el resto del repo. Por qué: son pocas
  llamadas HTTP y ya hay un cliente así para Groq.
- **Primero en local y luego en Notion.** La búsqueda escribe
  `builds/<persona>/jobs.json`; enviar a Notion es otro paso. Por qué: se puede probar
  todo sin token, y quien no use Notion también se beneficia.
- **Compatibilidad con reglas, no con IA.** Reutiliza la comparación de términos de
  `generate_cv.py`. Por qué: se puede explicar y repetir. La IA entra sólo si la prueba
  de las 30 vacantes no llega a 7 de 10.
- **La carta es un `.md`.** Por qué: es un borrador para corregir y pegar en un
  formulario. Un PDF bonito invita a no revisarlo.
- **No se omiten experiencias.** Hoy `adapt_locally` deja fuera las que no coinciden con
  la vacante, y eso crea huecos en las fechas. Se cambia antes de automatizar nada.

## Base de Notion «Vacantes»

| Propiedad | Tipo | Quién la escribe |
|---|---|---|
| Cargo | Título | Sistema o persona |
| Empresa, Ubicación, Salario | Texto | Sistema o persona |
| Modalidad, Fuente | Selección | Sistema o persona |
| Compatibilidad | Número | Sistema |
| Coincide, Falta | Texto | Sistema |
| Enlace | URL. Identifica la vacante para no duplicarla | Sistema o persona |
| Publicada | Fecha | Sistema |
| Estado | Nueva, Me interesa, Preparada, Postulada, Descartada | Persona, salvo «Nueva» y «Preparada» |

El texto de la vacante va en el cuerpo de la página. Los PDF se quedan en el equipo:
Notion guarda sólo el nombre del archivo.

## Archivos afectados

- `scripts/generate_cv.py`: conservar experiencias y nombre de archivo por vacante. Hoy
  siempre escribe `cv-<lang>-<perfil>-vacante.tex`, así que la segunda pisa a la primera.
- `scripts/job_sources.py` (nuevo): un conector por fuente, con la misma salida.
- `scripts/job_match.py` (nuevo): compatibilidad y sus razones.
- `scripts/find_jobs.py` (nuevo): comando de búsqueda.
- `scripts/notion_client.py` (nuevo): crear, leer y cambiar el estado.
- `scripts/prepare_application.py` (nuevo): hoja de vida y carta de las marcadas.
- `content/example/search.json` (nuevo): criterios de la persona ficticia.
- `.env.example`: `NOTION_TOKEN` y el identificador de la base.

## Riesgos

- **Pocas vacantes en Colombia.** Las dos fuentes son de tecnología y trabajo remoto. Se
  mide en la tarea 3; si no alcanza, se busca otra fuente con permiso antes de seguir.
- **Compatibilidad que engaña.** Una vacante puede nombrar React y pedir ocho años. Por
  eso el número va siempre con sus razones y se prueba contra el criterio de la persona.
- **Datos personales en Notion.** Allí van vacantes, no la hoja de vida.
- **Cambios en las API.** Cada conector se prueba con respuestas guardadas y se aísla.
- **La IA inventa.** La carta sale de datos con origen, y la persona la revisa.
