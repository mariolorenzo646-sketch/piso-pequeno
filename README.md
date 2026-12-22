# Piso Pequeño

Web estática de guías de orden y almacenaje para pisos pequeños.

## Generar

    python3 build.py

El resultado queda en `public/`. Se sube al repositorio junto con el código.

## Publicar con Cloudflare Pages

Conecta este repositorio, deja vacío el comando de compilación y usa `public` como carpeta de salida.

## Antes de publicar

- Rellena `TITULAR` y `CONTACTO` en `build.py` (el repositorio es público: lo que pongas se verá).
- Cuando tengas el ID de Amazon Afiliados, ponlo en `AMAZON_TAG`.
- Vuelve a ejecutar `python3 build.py`.
