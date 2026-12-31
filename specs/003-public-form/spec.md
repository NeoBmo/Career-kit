# Página para crear una hoja de vida

## Contexto y límites

Hoy, para usar Career Kit sin instalar nada, hace falta una cuenta de GitHub, una copia
privada y editar JSON. Quien busca trabajo no tiene por qué aprender eso.

Esta etapa empieza cuando la [002](../002-job-finder/spec.md) funcione para su autor.

Fuera de alcance de la primera versión: cuentas, base de datos, varios diseños, buscar
vacantes y usar IA. Contar la historia hablando o subir una hoja de vida vieja para que
una IA la ordene es la fase 2: cuesta dinero por uso y saca datos del equipo, así que
necesita su propia decisión.

## Objetivo

Que alguien que no sabe qué es GitHub llene un formulario desde el celular y descargue
una hoja de vida en PDF, gratis y sin crear una cuenta.

## Requisitos

- RF-01: EL SISTEMA pedirá los datos por pasos, en español y con un ejemplo por campo:
  contacto, perfil, experiencia, habilidades y estudios.
- RF-02: EL SISTEMA generará el PDF dentro del navegador. Los datos escritos no saldrán
  del equipo de la persona.
- RF-03: EL SISTEMA no pedirá documento de identidad, foto, fecha de nacimiento ni estado
  civil, y explicará por qué no hacen falta.
- RF-04: CUANDO falta un dato obligatorio, EL SISTEMA dirá cuál y cómo completarlo, junto
  al campo.
- RF-05: EL SISTEMA permitirá descargar los datos como `cv.json` y volver a abrirlos.
- RF-06: CUANDO la persona pega una vacante, EL SISTEMA propondrá un orden, mostrará qué
  cambia y dejará deshacerlo. No quitará experiencias por su cuenta.
- RF-07: EL SISTEMA dejará usar la página sin experiencia laboral.
- RF-08: SI el PDF pasa de dos páginas, ENTONCES EL SISTEMA lo avisará sin bloquear la
  descarga.

## Criterios de aceptación

- [ ] Tres personas que no programan crean su PDF desde el celular sin ayuda. Se anota
      dónde dudó cada una.
- [ ] Con la pestaña de red abierta, ninguna petición lleva datos del formulario.
- [ ] El PDF del ejemplo pasa la comprobación ATS del repo.
- [ ] El `cv.json` descargado pasa el validador de Python.
- [ ] A 375 px no hay scroll horizontal y todo se puede usar con teclado.
- [ ] La primera carga y la creación del PDF se miden en 4G lenta y el resultado se
      escribe aquí.
- [ ] Pasa las skills `web-quality-gate` y `legal-compliance` antes de publicarse.
