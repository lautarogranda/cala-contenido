# cala-contenido

Videos para las redes de Cala (Instagram @somoscala.lat) y el generador que los produce.

## Estructura

- `videos/`: videos finales (1080×1920, 30 fps, H.264). Buffer los toma desde su link público.
- `generador/engine.py`: motor de animación (texto, barras, anillos, planillas, etc.).
- `generador/videos.py`: un `vN()` por video, con el guion y los tiempos de cada escena.
- `generador/fonts/`: Fraunces y Plus Jakarta Sans en versiones estáticas (licencia SIL OFL, incluida).

## Cómo generar un video

Requiere Python 3 con Pillow y ffmpeg.

```bash
cd generador
python3 videos.py 7 preview 0 3.2 8.0   # cuadros de prueba en prev/
python3 videos.py 7 render              # video final en out/
```

Después copiar el archivo de `out/` a `videos/`.

## Carruseles y música

- `generador/carruseles.py`: carruseles 1080×1080 (se exportan a 2160 en `placas/`). Avisa con `DESBORDA` si un texto no entra. Requiere Playwright.
- `generador/music.py`: música de fondo original, generada por código. Se agrega sola al renderizar.
- Colores: los del design system de Cala (tokens). La arcilla va solo en eyebrows, cifras y el punto, nunca en palabras de un título.

## Reglas de estilo

- Marca: wordmark "cala." (Fraunces, punto en arcilla), colores Tinta / Arcilla / Papel, texto en Plus Jakarta Sans.
- Tagline: "Tu plata, con calma." Todo en voseo.
- Zona segura de anuncios Reels: el texto va entre y = 270 y y = 1248 (sin el 14% de arriba ni el 35% de abajo) y a más de 65 px de los costados.
- El primer cuadro ya muestra el gancho.
- Cierre estándar: "Escribinos CALMA por DM", sin firma. Tampoco firmar los textos con "Camil y Lautaro" (pedido de Lautaro, 29/12/2026).
- Placas: sin número de página ("2 de 7") ni "Deslizá".
- No decir "economistas" en el video ni en el texto de presentación.

## Reglas de contenido

- Solo cuidado de la plata y buenas prácticas: ingresos, gastos, ahorro, hábitos.
- Nunca instrumentos específicos, tasas ni promesas de rendimiento.
- Los casos de ejemplo son ficticios y lo dicen en pantalla.
- Los planes y precios salen de somoscala.lat; revisarlos antes de cada video que los mencione.

## Los primeros segundos (pedido de Lautaro, 29/12/2026)

- El primer cuadro ya tiene el gancho completo y legible: nunca una pantalla vacía ni media frase.
- Algo cambia antes del segundo 1. Lo útil (el dato, la respuesta) llega antes del segundo 3.
- Duración: de 11 a 17 segundos. Cortes secos, letra grande, una idea por pantalla.
- `generador/cortos.py`: versiones cortas (`python3 cortos.py 11 render`), se guardan en `videos/cortos/`.
