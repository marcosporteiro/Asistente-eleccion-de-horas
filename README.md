# Asistente de elección de horas UTU

App web para preparar y hacer la elección de horas docentes en UTU (DGETP, Uruguay).

**Usala acá:** https://marcosporteiro.github.io/Asistente-eleccion-de-horas/

## Qué hace
- Carga el PDF oficial de horas vacantes (subiendo el archivo o pegando la URL) y lo lee en el propio navegador.
- Filtra por área, turno, escuela y tipo (interinato o suplencia).
- Calcula tu cupo según la ronda y las horas que ya tenés.
- Arma planes A/B/C sin choques de horario y sugiere combinaciones.
- Modo "Día del acto" para ir tachando lo que otros toman y saber qué te queda.
- Modo día/noche y paletas de colores (incluida una personalizada).

Todo funciona sin servidor: los datos quedan solo en tu dispositivo. También se puede descargar `index.html` y abrirlo sin internet.

## Estructura
- `index.html`: la app lista para usar (incluye pdf.js).
- `fuente/app.html`: código fuente. `python fuente/build.py` genera `index.html`.
- `fuente/lib/`: pdf.js 3.11.174.

> No es una herramienta oficial de UTU. Verificá siempre los datos con el acto oficial.

## Licencia

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es) (Atribución-NoComercial-CompartirIgual). Ver [`LICENSE`](LICENSE).

- ✅ Usala, copiala, modificala y compartila gratis, dando crédito.
- 🚫 No se puede vender ni usar para ganar dinero.
- 🔁 Si la modificás y la compartís, que sea con esta misma licencia.

Incluye [pdf.js](https://github.com/mozilla/pdf.js) de Mozilla Foundation, bajo la [Licencia Apache 2.0](fuente/lib/LICENSE-pdfjs.txt).
