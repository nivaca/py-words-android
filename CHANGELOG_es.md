# Registro de cambios

Los cambios notables de py-words para Android. Las versiones están en
[GitHub](https://github.com/nivaca/py-words-android/releases).

## 2.30 — 2027-01-01

- py-words 3.52, en lugar de la 3.51 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).

## 2.29 — 2027-01-01

- py-words 3.51, en lugar de la 3.50 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).

## 2.28 — 2026-12-31

- py-words 3.50, en lugar de la 3.49 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).
- `tools/update-py-words.py` actualiza el repositorio de F-Droid con un
  Python 3.14 o posterior (el `python3` del sistema, o `python3.15`,
  `python3.14`): lanzado por la publicación de py-words, con su Python
  3.13, daba “tools/update.py needs Python 3.14 or later” y dejaba el
  repositorio como estaba; nuevo `tests/test_update.py`.

## 2.27 — 2026-12-28

- py-words 3.49, en lugar de la 3.48 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).
- Las notas que escribe `tools/update-py-words.py` para una versión dan la
  nueva dirección del repositorio de F-Droid (las de la 2.26 aún tenían la
  vieja, en Codeberg, y se corrigieron a mano).

## 2.26 — 2026-12-28

- py-words 3.48, en lugar de la 3.47 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).
- El repositorio de F-Droid está ahora en
  `https://nicolasvaughan.org/fdroid/repo`, en GitHub Pages; la dirección
  anterior, en Codeberg, ya no se actualiza. La clave es la misma, pero hay
  que volver a añadirlo en F-Droid.

## 2.25 — 2026-12-27

- **Zenodo:** el código de cada versión se deposita en Zenodo, con un
  DOI para cada una bajo el DOI de concepto
  [10.5281/zenodo.25703075](https://doi.org/10.5281/zenodo.25703075); la
  2.24 fue la primera. `tools/zenodo.py` y `tests/test_zenodo.py` (28
  pruebas) vienen de las otras apps, y `.zenodo.json` guarda los
  metadatos. `tools/update-py-words.py` reúne el depósito antes de subir
  nada y lo sube después de la versión de GitHub, con `--zenodo-draft` y
  `--no-zenodo`; primero comprueba que haya token.
- `SHA256SUMS` y su firma se hacen en `build/release/`, y el depósito en
  `build/zenodo/`; los dos se borran después de publicar, así que en
  `dist/` quedan solo el APK y su firma.
- La clave pública es ahora `GPG-KEY-py-words-android.asc`, la misma clave;
  hasta la 2.24 era `py-words-signing-key.asc`.
- La cuarta captura de la tienda y de los README muestra el diálogo de
  Ajustes, en lugar del menú de las fuentes que la 2.5 quitó.
- Comillas inglesas (“ ”) en lugar de las angulares en los textos en
  español y en `tools/update-py-words.py`; el encabezado de los registros
  de cambios apunta solo a las versiones de GitHub.

## 2.24 — 2026-12-27

- La ventana de consentimiento de cookies de la universidad (Usercentrics)
  ya no aparece en la app, ni en el teléfono ni con la página web: el
  WebView responde a su script (`*.usercentrics.eu`, `*.usercentrics.com`)
  con un archivo vacío, en `shouldInterceptRequest`.
- La casilla de búsqueda empieza en minúscula: el teclado ya no pone
  mayúscula al principio de cada búsqueda (con la tecla de mayúsculas aún
  se puede). Al cargar cada página, la app pone `autocapitalize="none"` en
  sus campos de texto.

## 2.23 — 2026-12-17

- py-words 3.47, en lugar de la 3.46 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).

## 2.22 — 2026-12-17

- py-words 3.46, en lugar de la 3.45 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).

## 2.21 — 2026-12-15

- py-words 3.45, en lugar de la 3.44 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).

## 2.20 — 2026-12-15

- py-words 3.44, en lugar de la 3.43 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).

## 2.19 — 2026-12-10

- py-words 3.43, en lugar de la 3.42 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).

## 2.18 — 2026-12-10

- py-words 3.42, en lugar de la 3.41 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).
- El guion de publicación (`tools/update-py-words.py`) pone la etiqueta
  con nicolasvaughan@proton.me, la dirección de la clave de firma, como la
  de quien etiqueta, para que GitHub la muestre como verificada; los
  commits conservan la suya.

## 2.17 — 2026-12-04

- py-words 3.41, en lugar de la 3.40 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).
  El diccionario y su página son los mismos de la 3.40; solo cambió el
  número de la versión.

## 2.16 — 2026-12-03

- py-words 3.40, en lugar de la 3.39 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).
  El diccionario y su página son los mismos de la 3.39; solo cambió el
  número de la versión.

## 2.15 — 2026-12-03

- py-words 3.39, en lugar de la 3.38 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).

## 2.14 — 2026-12-02

- py-words 3.38, en lugar de la 3.37 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).

## 2.13 — 2026-12-02

- py-words 3.37, en lugar de la 3.36 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).

## 2.12 — 2026-12-02

- py-words 3.36, en lugar de la 3.35 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).

## 2.11 — 2026-11-28

- py-words 3.35, en lugar de la 3.34 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).

## 2.10 — 2026-11-28

- py-words 3.34, en lugar de la 3.33 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).

## 2.9 — 2026-11-27

- py-words 3.33, en lugar de la 3.32 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).

## 2.8 — 2026-11-26

- py-words 3.32, en lugar de la 3.31 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).

## 2.7 — 2026-11-24

- py-words 3.31, en lugar de la 3.30 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).
  El diccionario y su página son los mismos de la 3.30; solo cambió el
  número de la versión.

## 2.6 — 2026-11-23

- Cada versión lleva también `SHA256SUMS`, con el SHA-256 del APK, y su
  firma OpenPGP `SHA256SUMS.asc`; la 2.5 los recibió después. Antes de
  etiquetar o subir nada, `tools/update-py-words.py` comprueba todas las
  firmas solo con la clave pública, como lo haría un usuario, y la de la
  etiqueta, y se detiene si alguna falla.
- `tools/update-py-words.py` publica también cambios de la app solos,
  con el mismo py-words, cuando los registros de cambios tienen una
  sección “Sin publicar” (la 2.5 fue la primera).

## 2.5 — 2026-11-23

- El menú ya no elige entre la página web y el diccionario del teléfono:
  tiene **Volver a cargar**, **Ajustes** y, con la página web, **Abrir
  en el navegador**. La página web es ahora una opción de **Ajustes**
  (“Usar la página web…”), apagada si no se elige; el diccionario del
  teléfono es siempre el de omisión.
- Si se cambiaba a la página web mientras el diccionario del teléfono
  aún cargaba, “Cargando el diccionario…” se quedaba sobre la página;
  ya no.

## 2.4 — 2026-11-22

- py-words 3.30, en lugar de la 3.29 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).
  El diccionario y su página son los mismos de la 3.29; solo cambió el
  número de la versión.

## 2.3 — 2026-11-22

- py-words 3.29, en lugar de la 3.28 ([sus
  cambios](https://github.com/nivaca/py-words/blob/main/CHANGELOG_es.md)).
  El diccionario y su página son los mismos de la 3.28; solo cambió el
  número de la versión.
- `tools/update-py-words.py` pone en la app el py-words más nuevo y
  publica la versión de la app que lo lleva; la herramienta de versiones
  de py-words lo corre al final de cada versión de py-words. Las notas de
  cada versión dicen cómo recibir las nuevas solas con Obtainium.

## 2.2 — 2026-11-21

- El APK es ahora solo para dispositivos ARM de 64 bits (`arm64-v8a`),
  los teléfonos y tabletas que usan Android: ya no lleva Python para
  x86_64, donde la app se cerraba al arrancar Python (visto en el
  emulador). Pesa unos 28 MB en lugar de 42.
- Una ficha y una receta de compilación para F-Droid, en
  `fastlane/metadata/android/` y `fdroid/`.
- La compilación ya no fija `android.useAndroidX=false`, de lo que el
  plugin de Android ahora advierte.

## 2.1 — 2026-11-21

- El teléfono es ahora la fuente por omisión: la app empieza con py-words
  en el teléfono, salvo que se haya elegido En línea en el menú.
- Las versiones publicadas van firmadas con OpenPGP, con la clave que
  firma los paquetes de py-words (`py-words-signing-key.asc`): la etiqueta,
  y el APK en un archivo `.apk.asc` que hace la compilación.

## 2.0 — 2026-11-21

- py-words puede correr ahora en el teléfono, sin internet: la app lleva
  py-words 3.28 (de su repositorio de GitHub, como submódulo de git) y un
  Python 3.13 para correrlo (Chaquopy), y muestra la misma página del
  sitio.
- Una barra fina arriba dice de dónde viene py-words; su menú cambia entre
  En línea y En este teléfono, conservando la búsqueda en pantalla, y
  tiene Volver a cargar y Abrir en el navegador.
- Si no se llega al sitio, la pantalla de error ofrece la copia del
  teléfono.
- Los enlaces al sitio se abren en la fuente elegida.
- El APK pesa ahora unos 42 MB, y necesita un dispositivo de 64 bits.

## 1.0 — 2026-11-21

- Primera versión: la versión web de py-words
  (<https://py-words.uniandes.edu.co>) a pantalla completa en un WebView,
  en modo claro u oscuro según el sistema.
- Las páginas del sitio se abren en la app; los demás enlaces, en el
  navegador.
- Atrás vuelve a la página anterior del sitio.
- Los ajustes del sitio, guardados en su galleta, se conservan de una vez
  a otra.
- Búsqueda desde otras apps: el texto seleccionado (*Buscar en py-words*),
  el texto compartido y los enlaces al sitio.
- Una pantalla con *Volver a intentarlo* cuando no se llega al sitio;
  interfaz en inglés y en español.
