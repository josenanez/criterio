# /criterio-vulnerability:vuln-scan 

Corrí `/vuln-scan` para el periodo 2026-10, con fecha 2026-10-15, y la corrida quedó registrada.

- **Términos:** ya estaban vigentes, en la versión 1.6 y aceptados con la versión 2.5.0 del plugin. No hizo falta registrar de nuevo la aceptación a nombre de José Francisco Ñáñez.
- **Exportaciones:** las tres de `50-escaneos/` se reconocieron sin columnas faltantes ni preguntas.
- **Resultado:** hay 3 vulnerabilidades abiertas en el último escaneo de cada activo, y el catálogo KEV trae 2 entradas. El motor no calculó señales nuevas.
- **Un punto que conviene leer con cuidado:** el reporte dice "Nada abierto en lo que procesa este comando" y a la vez cuenta 3 abiertas. No lo corregí, porque el reporte se muestra tal cual.
- **Lo que no se abrió:** el motor excluyó por omisión `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`, porque son credenciales, llaves o respaldos.
- **Publicación:** no se publica nada en Rostrum.

El reporte completo quedó en `estado-seguridad/900777888-cooperativa-control-sintetica/corridas/salida-vuln-scan.md`. Es el que escribe el motor en `vulnerabilidades/2026-10/reporte-vuln-scan.md`.

Dos cosas del entorno. El comando `escaneo` no aceptó rutas relativas a la carpeta de seguridad, así que usé la ruta completa de cada archivo. Y no pasé `--today` a `escaneo`, porque no lo acepta, ni a `terminos`, `inventario` y `excluidos`, porque su salida no usa la fecha; sí se lo pasé a `compute`, `reporte` y `corrida`.