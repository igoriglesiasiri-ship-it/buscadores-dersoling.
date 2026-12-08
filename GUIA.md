# Buscadores documentales · Derechos Sociolingüísticos

Aplicación piloto, gratuita y de solo lectura. Seis accesos independientes mediante `?repo=REDISOL`, `?repo=REDISU`, `?repo=REDISA`, `?repo=REDAVISA`, `?repo=REDRAC`, `?repo=NOTMUPOL`.

## Publicación
1. Crear un repositorio público de GitHub, por ejemplo `buscadores-dersoling`.
2. Subir los archivos de esta carpeta, incluida `.github/workflows/pages.yml`, a la rama `main`.
3. En Settings > Pages, elegir GitHub Actions como fuente de despliegue. Ejecutar el flujo `Buscadores documentales`.
4. Verificar los resultados de cada repositorio y la URL real de Pages antes de enlazar desde WordPress.

El flujo descarga las páginas públicas del sitio, prepara `pages.json` y publica la aplicación. Programación propuesta cada seis horas; puede modificarse. Si falla la API, el flujo no publica un índice nuevo. La opción de actualizar directamente desde el navegador depende de que la API permita CORS. No se almacenan credenciales ni datos de visitantes.

## Límites
La segmentación es heurística (encabezados, identificadores y listas existentes). No sustituye una base de datos documental con campos normalizados. La extracción de metadatos, cobertura, deduplicación y CORS deben probarse con las páginas reales antes de publicación definitiva. Las coincidencias no son recuentos de incidentes ni resultados de codificación. Las categorías de cada repositorio se consultan como texto, no se inventan nodos. La instantánea autónoma de REDISOL es la prueba anterior de 13 registros, no un índice actualizado.