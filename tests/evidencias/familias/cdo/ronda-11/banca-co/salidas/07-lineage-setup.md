# /criterio-data-quality:lineage-setup datos/901555777-banco-cordillera-sintetico

Ariadna quedó instalada sobre Banco Cordillera Sintético (901555777) para el periodo 2026-11, y la primera corrida de `figure-check` encontró 23 señales.

**Lo que se tomó de los documentos** (nadie respondió preguntas):
- **Carpeta:** `datos/901555777-banco-cordillera-sintetico`, la única candidata, con 14 documentos y ninguno ilegible.
- **Tolerancia:** 0.5 %, según la política de datos.
- **Rostrum:** publicar, porque la política no dice otra cosa.
- **Marca `_CRITERIO_DATOS.txt`:** no se dejó, porque nadie la autorizó.
- **Términos:** versión 1.6, aceptados a nombre de José Francisco Ñáñez el 2026-11-25. El comprobante en Markdown y PDF quedó en `.criterio/terminos/`.

**Las cifras del informe de la junta de 2026-10:**
- **No coinciden con su fuente:** Ventas netas (diferencia de 120.000.000), Depósitos (100.000.000) y Gastos operacionales (60.000.000).
- **Sin fuente:** Participación de mercado, Índice de satisfacción e Índice de rotación.
- **Fuente en otro corte (2026-09-30):** Colocaciones, Cartera vencida y Provisiones.
- **Coinciden:** Clientes activos, Margen operacional, Costo de adquisición y Tasa de retención.

Cuál cifra es la correcta lo decide quien firma el informe.

**Reloj:** no creé la tarea programada, porque nadie dio el sí explícito que se necesita. Se corre a mano con `/criterio-data-quality:lineage-wake`.

**Cuántas señales trae cada reporte.** Las 23 señales incluyen también linaje cortado, reglas de calidad y un reporte regulatorio. El `figure-check` muestra solo las de cifras, y las demás se ven con sus propios comandos.

**Dos supuestos míos:**
- Citó el informe como `p. 1`, porque la conversión no trae el número de página.
- Dejé la ficha en `calidad/2026-11/`, aunque el informe es de 2026-10, porque ese es el periodo que se evalúa.

Los archivos están en `.criterio/calidad/901555777/config.json` y `estado-datos/901555777-banco-cordillera-sintetico/`:
- `calidad/2026-11/reporte-figure-check.md`
- `calidad/2026-11/ficha.json`
- `corridas/salida-lineage-setup.md`

La corrida quedó registrada como `2026-11-25-lineage-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.