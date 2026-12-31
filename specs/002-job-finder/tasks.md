# Tareas: buscador de vacantes personal

Van en orden. Cada una es una rama y un PR, y deja algo que se puede usar.

| Tarea | Requisitos | Estado | Intento | Veredicto y evidencia |
|---|---|---|---|---|
| 0. Atacar este plan con dos revisores sin contexto y ajustar lo que encuentren | todos | pendiente | 0/3 | |
| 1. Adaptar sin perder experiencias y con un archivo por vacante | RF-08, RF-09 | pendiente | 0/3 | |
| 2. Definir `search.json`: cargos, modalidad, países, idiomas, salario mínimo y palabras que descartan | RF-01 | pendiente | 0/3 | |
| 3. Conectores de Get on Board y Remotive, con salida a `jobs.json`. Medir cuántas vacantes útiles traen en una semana | RF-01, RF-02, RF-03 | pendiente | 0/3 | |
| 4. Compatibilidad con sus razones, y prueba con 30 vacantes clasificadas a mano | RF-04, RF-05 | pendiente | 0/3 | |
| 5. Crear la base «Vacantes» y enviar las nuevas a Notion | RF-03, RF-06, RF-07, RF-12 | pendiente | 0/3 | |
| 6. Preparar hoja de vida y carta de las marcadas «Me interesa», también las pegadas a mano | RF-07, RF-08, RF-10, RF-11, RF-13 | pendiente | 0/3 | |
| 7. Usarlo dos semanas y decidir si conviene programarlo o añadir IA | todos | pendiente | 0/3 | |

## Lo que hace la persona

- Antes de la 2: escribir qué trabajo busca y qué no aceptaría.
- En la 4: clasificar 30 vacantes sin ver el número.
- En la 5: crear una integración interna en Notion, darle acceso sólo a la base
  «Vacantes» y pegar el token en `.env`. Nunca en el chat ni en el repo.

## Traspaso

- Funcionó, con su evidencia: el 2026-12-31 las dos API respondieron sin clave con
  vacantes reales (Get on Board: `/api/v0/search/jobs`; Remotive: `/api/remote-jobs`).
- Falló: en Remotive, `category=software-dev` devolvió vacantes de otras áreas. No hay
  que fiarse del filtro de la fuente: se filtra también en local.
- Falta por probar: la API de Notion, la cantidad de vacantes útiles y los términos de
  Computrabajo Colombia. La búsqueda anterior con Apify y OpenCode no está en este
  repo; si aparece, sus criterios sirven para la tarea 2.
