# Plan: página para crear una hoja de vida

## Decisiones

- **Sitio estático en GitHub Pages.** Por qué: es gratis y, sin servidor, no hay dónde
  guardar los datos de nadie.
- **El contrato es `cv.json`.** Por qué: quien empiece en la página puede seguir en el
  repo, y al revés.
- **El motor del PDF se decide con un prototipo.** LaTeX no corre en el navegador de
  forma práctica. El candidato es Typst con WebAssembly; la alternativa es HTML con la
  impresión del navegador, mucho más liviana pero con menos control del resultado.
- **Dos motores sólo mientras haga falta.** Si Typst iguala el diseño, se evalúa que
  reemplace a LaTeX también en el repo. Mantener dos diseños iguales es trabajo doble.
- **Sin IA en la primera versión.** Una clave de API en una página pública la puede usar
  cualquiera. Con IA haría falta un servidor, un límite de gasto y otro aviso de
  privacidad.

## Archivos afectados

- `web/` (nuevo): la página.
- `.github/workflows/`: publicar `web/` cuando la persona lo apruebe.
- `docs/guia.md`: la página pasa a ser el camino principal.

## Riesgos

- **Peso.** La documentación de typst.ts declara 7,6 MB de compilador, más las fuentes.
  Se carga sólo al crear el PDF y se mide en 4G lenta. Si no es aceptable, gana HTML.
- **Impresión en el celular.** La alternativa HTML depende de cada navegador; se prueba
  en Android e iPhone reales.
- **Dos validadores.** Los casos de prueba de `cv.json` se comparten entre Python y la
  página para que no se separen.
