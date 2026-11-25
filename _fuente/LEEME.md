# Web de Presupuesta (presupuesta.net)

HTML estático para Hostinger. Las páginas se **generan**: no edites a mano `index.html` ni `ejemplos/*.html`.

## Cambiar algo
- Portada: `_fuente/inicio.html`
- Preguntas de la portada, fundador (nombre y foto) y textos legales: `_fuente/textos.py`
- Ejemplos de presupuestos: `_fuente/ejemplos.py` (los importes los calcula el generador)
- Cabecera, pie, SEO, datos estructurados, sitemap y llms.txt: `_fuente/generar.py`
- Estilos y JavaScript: `assets/site.css` y `assets/site.js`

Después ejecuta, desde la carpeta de la web:

    python3 _fuente/generar.py

## Subir a Hostinger
Sube todo **menos** `_fuente/` y `.git/` a `public_html`. Antes de sobrescribir el `.htaccess`, mira si Hostinger
ya tenía uno con reglas propias y júntalas.

## Contacto, anuncios y perfiles (`_fuente/textos.py`)
- El WhatsApp y el teléfono están en `generar.py` (`WHATSAPP`, `WHATSAPP_VISIBLE`) y en `TITULAR` de `textos.py`.
  Todas las páginas llevan un botón flotante de WhatsApp para dudas (en el móvil sube cuando aparece la barra de «Probar»).
- `MEDICION`: pon el ID de Google (`"G-XXXX AW-XXXX"`) y, si quieres, las etiquetas de conversión de Google Ads.
  Solo se carga si el visitante acepta las cookies, y la política de cookies y el aviso se actualizan solos al regenerar.
  Se miden los clics en «Probar gratis» (registro) y en WhatsApp.
- `REDES`: URL de los perfiles de Presupuesta (LinkedIn, Instagram, YouTube, ficha de Google, Capterra…). Van al schema (`sameAs`).

## IndexNow (Bing y, a través de él, ChatGPT)
El archivo `467493c2b67f1ffbfb56e548412d03a2.txt` de la raíz es la clave de IndexNow: súbelo con lo demás.
Después de cada subida, avisa a Bing de las páginas cambiadas, por ejemplo:

    curl "https://api.indexnow.org/indexnow?url=https://presupuesta.net/&key=467493c2b67f1ffbfb56e548412d03a2"

## Después de subir: comprobar (Terminal)

    for u in / /index.html /_fuente/generar.py /noexiste; do printf "%-22s " "$u"; curl -s -o /dev/null -w "%{http_code} %{redirect_url}\n" "https://presupuesta.net$u"; done
    curl -s -o /dev/null -w "www → %{http_code} %{redirect_url}\n" https://www.presupuesta.net/

Debe salir: 200 en `/`, **301 → /** en `/index.html`, **403** en `/_fuente/…`, 404 en `/noexiste` y **301** de `www` a `https://presupuesta.net/`.
Si no, el `.htaccess` de este repositorio no se está aplicando en Hostinger.
