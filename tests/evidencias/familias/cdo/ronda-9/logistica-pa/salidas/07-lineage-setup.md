# /criterio-data-quality:lineage-setup datos/155790123-2-2018-operador-logistico-de-colon-sintetico

Soy Ariadna. Sigo cada cifra de los informes hasta su fuente, su corte y su linaje; no corrijo cifras.

Quedé instalada sobre **Operador Logístico de Colón Sintético (RUC 155790123-2-2018)**. De las 9 cifras del informe a la junta, 3 coinciden con su fuente, 2 no coinciden, 2 son de otro corte y 2 no tienen fuente.

**Lo que dejé configurado**
- **Carpeta:** `datos/155790123-2-2018-operador-logistico-de-colon-sintetico`. Era la única candidata, ya estaba marcada y sigue la estructura. Respuesta tomada: sí.
- **Inventario:** 11 documentos, ninguno fuera de lugar ni ilegible.
- **Entidad, país (PA), moneda (USD) y estado:** los saqué de la configuración que ya había dejado Custodia. El estado queda en `estado-datos/155790123-2-2018-operador-logistico-de-colon-sintetico`.
- **Periodo:** 2026-11, como dijiste.
- **Tolerancia:** 0.5 %. Sale de `00-referencia/politica_de_datos.pdf`: «no puede diferir de su fuente en más del 0.5 % al mismo corte».
- **Publicar en Rostrum:** sí, porque la política de datos no dice otra cosa.
- **Marca de la carpeta:** ya existía, así que no la volví a dejar.
- **Términos 1.6:** los mostré tal cual. Quedaron aceptados por José Francisco Ñáñez el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-data-quality-1.5.1-2026-11-25.md` y en `.pdf`.
- **Configuración:** `.criterio/calidad/155790123-2-2018/config.json`, validada sin problemas.

**Primera ficha:** procesé `20-informes/informe_junta_2026-10.pdf` y llevé a la ficha sus 9 cifras. Todas tienen el corte 2026-10-31 que declara el informe. Las crucé contra `30-calidad/cifras_fuente.xlsx`.

# Cada cifra contra su fuente · Operador Logístico de Colón Sintético · periodo 2026-11

**Entidad:** Operador Logístico de Colón Sintético (155790123-2-2018) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.5.1 · **Comando:** `figure-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | `figure_differs_from_source` | «Fletes netos»: el informe trae 9,520,000,000 y la fuente 9,400,000,000 al mismo corte, 2026-10-31. Diferencia de 120,000,000, más allá de la tolerancia del 0.5 % | 120,000,000.00 | informe · `cifras_fuente.xlsx` fila 6 |
| 2 | `figure_differs_from_source` | «Recaudo contra entrega»: el informe trae 5,100,000,000 y la fuente 5,000,000,000 al mismo corte, 2026-10-31. Diferencia de 100,000,000, más allá de la tolerancia del 0.5 % | 100,000,000.00 | informe · `cifras_fuente.xlsx` fila 10 |
| 3 | `figure_without_source` | «Índice de satisfacción»: 8.1 no tiene fuente en el linaje ni en las cifras de la fuente exportadas | 8.10 | informe |
| 4 | `figure_without_source` | «Índice de rotación del inventario en bodega»: 4.2 no tiene fuente en el linaje ni en las cifras de la fuente exportadas | 4.20 | informe |
| 5 | `cutoff_mismatch` | «Contenedores movilizados»: el informe declara el corte 2026-10-31, pero su cifra, 7,600,000,000, es la de la fuente al 2026-09-30 | 7,600,000,000.00 | informe · `cifras_fuente.xlsx` fila 13 |
| 6 | `cutoff_mismatch` | «Fletes por cobrar vencidos»: el informe declara el corte 2026-10-31, pero su cifra, 1,180,000,000, es la de la fuente al 2026-09-30 | 1,180,000,000.00 | informe · `cifras_fuente.xlsx` fila 3 |

## El resultado (tolerancia 0.5 %)

| Indicador | Corte | En el informe | En la fuente | Estado |
|---|---|---|---|---|
| Fletes por cobrar vencidos | 2026-10-31 | 1,180,000,000 | 1,250,000,000 | otro corte |
| Clientes con envíos | 2026-10-31 | 84,200 | 84,200 | coincide |
| Fletes netos | 2026-10-31 | 9,520,000,000 | 9,400,000,000 | distinta |
| Margen operacional | 2026-10-31 | 3,400,000,000 | 3,400,000,000 | coincide |
| Recaudo contra entrega | 2026-10-31 | 5,100,000,000 | 5,000,000,000 | distinta |
| Contenedores movilizados | 2026-10-31 | 7,600,000,000 | 7,800,000,000 | otro corte |
| Costo por envío | 2026-10-31 | 185,000 | 185,000 | coincide |
| Índice de satisfacción | 2026-10-31 | 8.1 | — | sin fuente |
| Índice de rotación del inventario en bodega | 2026-10-31 | 4.2 | — | sin fuente |

Cuál cifra es la correcta lo decide quien firma el informe: aquí se dice cuál no coincide con su fuente.

**Lo que no se pudo procesar:** todo lo que llegó se procesó. **Preguntas:** ninguna. **Fuentes:** `20-informes/informe_junta_2026-10.pdf`, `30-calidad/cifras_fuente.xlsx`, F-01, F-02.

Saqué esta vista del reporte completo, que quedó en `estado-datos/155790123-2-2018-operador-logistico-de-colon-sintetico/calidad/2026-11/reporte-figure-check.md`.

---

El cálculo del periodo encontró 14 señales. Las 8 que no salen en este reporte son 2 de linaje cortado, 2 de datos críticos sin regla, 2 de reglas por debajo de su umbral y 2 de reglas que no se corrieron. Las muestran `/criterio-data-quality:lineage-check` y `/criterio-data-quality:rule-check`.

**Cuándo vuelvo:** sin reloj. Para crear la tarea programada hace falta un sí explícito, y en esta sesión nadie lo dio. Se corre a mano con `/criterio-data-quality:lineage-wake`.

La corrida quedó registrada como `2026-11-25-lineage-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.