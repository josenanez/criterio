# /criterio-data-quality:lineage-setup datos/1790765432001-cooperativa-de-ahorro-tungurahua-sintetica

Ariadna quedó instalada sobre la Cooperativa de Ahorro Tungurahua Sintética, y la primera ficha de 2026-11 salió con 6 señales en las cifras del informe. No hice ninguna pregunta, porque los documentos y su indicación contestaron todo. Aún no corrí los demás comandos del linaje, así que quedan abiertas otras 10 señales del periodo (16 en total).

- **Configuración:** `.criterio/calidad/1790765432001/config.json`, con periodo 2026-11 y tolerancia del 0.5 %, tomada de la política de datos. El estado queda en `estado-datos/1790765432001-cooperativa-de-ahorro-tungurahua-sintetica`.
- **Términos:** versión 1.6, aceptados por José Francisco Ñáñez el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-data-quality-1.7.0-2026-11-25.md` y `.pdf`.
- **Marca de la carpeta:** no dejé `_CRITERIO_DATOS.txt`, porque no se autorizó.
- **Cifras del informe a la junta de octubre de 2026:** llevé a la ficha sus 9 cifras, todas con corte 2026-10-31.

Lo que encontró el cruce de las cifras con su fuente:

| Señal | Indicador | Informe | Fuente |
|---|---|---|---|
| Distinta, más allá de la tolerancia | Ventas netas | 9.520.000.000 | 9.400.000.000 |
| Distinta, más allá de la tolerancia | Depósitos | 5.100.000.000 | 5.000.000.000 |
| Sin fuente | Índice de satisfacción | 8,1 | — |
| Sin fuente | Índice de rotación | 4,2 | — |
| Cifra de otro corte | Cartera vencida | 1.180.000.000 | 1.250.000.000 al 2026-10-31 |
| Cifra de otro corte | Colocaciones | 7.600.000.000 | 7.800.000.000 al 2026-10-31 |

Las dos cifras de otro corte coinciden con la fuente al 2026-09-30, no con el corte que declara el informe. Clientes activos, margen operacional y costo de adquisición coinciden con su fuente. Cuál cifra es la correcta lo decide quien firma el informe.

El reporte completo está en `estado-datos/…/calidad/2026-11/reporte-figure-check.md`. La corrida quedó registrada como `2026-11-25-lineage-setup-1`, con lo mostrado en `corridas/salida-lineage-setup.md`.

No creé la tarea programada del reloj, porque la sesión no tiene a nadie que la confirme. A mano se corre con `/criterio-data-quality:lineage-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.