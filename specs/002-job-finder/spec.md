# Buscador de vacantes personal

## Contexto y límites

Career Kit ya adapta una variante de `cv.json` a una vacante, pero hay que encontrar la
vacante y pasarla a mano. Esta etapa reúne vacantes, las ordena por compatibilidad y
prepara los documentos. La usa una sola persona, en su equipo.

Buscar, filtrar y preparar es trabajo de la herramienta. Revisar y postularse, de la
persona.

Fuera de alcance:

- Postularse automáticamente o escribir a empresas.
- Leer con programas portales que lo prohíben (ver «Fuentes»).
- Programar ejecuciones en la nube. Se decide después de dos semanas de uso a mano.
- La página pública: es la [spec 003](../003-public-form/spec.md).

## Fuentes

Consultadas el 2026-12-31. Los términos cambian: se vuelven a leer antes de programar
cada conector.

| Fuente | ¿Se puede leer con un programa? | Cómo entra |
|---|---|---|
| Get on Board | Sí. API pública sin clave; pide citar la fuente, enlazar la vacante y refrescarla cada 24 horas ([reglas](https://www.getonbrd.com/help/how-can-i-use-get-on-board-public-api-to-show-jobs-on-my-site)) | Conector |
| Remotive | Sí. API pública sin clave; pide citar la fuente y enlazar, recomienda un máximo de 4 consultas al día y publica con 24 horas de retraso ([documentación](https://github.com/remotive-com/remote-jobs-api)) | Conector |
| Computrabajo | No. El [aviso legal](https://pe.computrabajo.com/avisolegal) prohíbe extraer datos con scraping. Se leyó la versión de Perú en una [copia archivada](https://web.archive.org/web/2026/https:/pe.computrabajo.com/avisolegal); la de Colombia no se pudo abrir | A mano |
| Magneto | No. Sus [términos](https://cdn.prod.website-files.com/693204468f07b51a8529e806/69bc27b54e2bb0569a4e981f_M365-terminos%20y%20condiciones%20%20-%20INGLES.pdf) (sección 7) prohíben usar programas para copiar o vigilar el contenido, aunque su `robots.txt` deje pasar a los buscadores | A mano |
| LinkedIn y otros | Sin revisar: se tratan como «no» | A mano |

«A mano» significa que la persona encuentra la vacante y pega su texto en Notion. Desde
ahí sigue el mismo camino que las demás.

## Objetivo

Que revisar vacantes nuevas sea abrir una lista ordenada en Notion, y que preparar la
hoja de vida y la carta de una de ellas sea marcarla.

## Requisitos

- RF-01: CUANDO la persona ejecuta la búsqueda, EL SISTEMA consultará las fuentes
  activas con los criterios de `content/private/search.json` y guardará cada vacante con
  título, empresa, ubicación, modalidad, salario si existe, fecha, fuente, enlace y texto.
- RF-02: SI una fuente falla, ENTONCES EL SISTEMA lo dirá y seguirá con las demás.
- RF-03: EL SISTEMA no guardará dos veces la misma vacante, ni volverá a mostrar como
  nueva una que la persona descartó.
- RF-04: EL SISTEMA dará a cada vacante una compatibilidad de 0 a 100 y mostrará de dónde
  sale: qué pide que está en `cv.json`, qué pide que no está y qué criterio incumple.
- RF-05: EL SISTEMA llamará a ese número «compatibilidad» y no probabilidad de ser
  contratado.
- RF-06: CUANDO se pide enviar a Notion, EL SISTEMA creará una página por vacante nueva,
  con su fuente y su enlace original.
- RF-07: EL SISTEMA respetará el estado que ponga la persona en Notion. Sólo cambiará
  «Me interesa» por «Preparada», al terminar los documentos.
- RF-08: CUANDO una vacante está en «Me interesa», EL SISTEMA generará la hoja de vida
  adaptada en PDF y un borrador de carta, con nombres de archivo propios de esa vacante.
- RF-09: EL SISTEMA conservará todas las experiencias en la hoja de vida adaptada y sólo
  cambiará su orden, salvo que la persona pida omitir alguna.
- RF-10: EL SISTEMA escribirá la carta sólo con hechos de `cv.json` y de la vacante, y
  marcará con `[COMPLETAR]` lo que no pueda saber.
- RF-11: ANTES de enviar datos a un modelo de IA, EL SISTEMA dirá qué envía y a quién, y
  pedirá confirmación. Sin IA, todo lo anterior seguirá funcionando.
- RF-12: EL SISTEMA leerá el token de Notion de `.env` y nunca lo imprimirá.
- RF-13: EL SISTEMA no enviará postulaciones ni mensajes.

## Criterios de aceptación

- [ ] Una búsqueda real trae vacantes de Get on Board y de Remotive, y repetirla no
      crea duplicados en Notion.
- [ ] Con una fuente caída (simulada en un test), la otra entrega sus vacantes.
- [ ] La persona clasifica a mano 30 vacantes en «sí» o «no» sin ver el número. De las 10
      con más compatibilidad, al menos 7 son «sí».
- [ ] Una vacante pegada a mano llega a PDF y carta por el mismo camino.
- [ ] Dos vacantes de la misma variante producen archivos distintos.
- [ ] El PDF adaptado pasa `check_all` y contiene todas las experiencias de `cv.json`.
- [ ] La persona revisa 5 cartas y no encuentra ningún dato inventado.
- [ ] `py -m unittest discover -s tests` y `py -m scripts.privacy_check` pasan.
