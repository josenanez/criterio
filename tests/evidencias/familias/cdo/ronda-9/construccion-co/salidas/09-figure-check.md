# /criterio-data-quality:figure-check 

Términos vigentes (aceptados por José Francisco Ñáñez el 2026-11-25). De las 9 cifras del informe de junta, 3 coinciden con su fuente, 2 difieren, 2 no tienen fuente y 2 son de otro corte.

# Cada cifra contra su fuente · Constructora de la Sabana Sintética · periodo 2026-11

**Corte:** 2026-11-25 · **Agente:** Ariadna 1.5.1 · **Tolerancia de la política de datos:** 0.5 %

## Lo que hay que atender

| # | Señal | Cifra | Qué pasa | Cita |
|---|---|---|---|---|
| 1 | No coincide con la fuente | Ventas escrituradas | El informe trae 9,520,000,000 y la fuente 9,400,000,000 al corte 2026-10-31. La diferencia es de 120,000,000, más allá de la tolerancia. | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 6 |
| 2 | No coincide con la fuente | Recaudo de cuotas iniciales | El informe trae 5,100,000,000 y la fuente 5,000,000,000 al corte 2026-10-31. La diferencia es de 100,000,000, más allá de la tolerancia. | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 10 |
| 3 | Sin fuente | Índice de satisfacción (8.1) | No tiene fuente en el linaje ni en las cifras de la fuente exportadas. | `20-informes/informe_junta_2026-10.pdf` |
| 4 | Sin fuente | Índice de rotación del inventario de unidades (4.2) | No tiene fuente en el linaje ni en las cifras de la fuente exportadas. | `20-informes/informe_junta_2026-10.pdf` |
| 5 | Otro corte | Avance de obra facturado | El informe declara el corte 2026-10-31, pero su cifra, 7,600,000,000, es la de la fuente al 2026-09-30. | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 13 |
| 6 | Otro corte | Cuotas vencidas | El informe declara el corte 2026-10-31, pero su cifra, 1,180,000,000, es la de la fuente al 2026-09-30. | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 3 |

## El resultado

| Indicador | Corte | En el informe | En la fuente | Estado |
|---|---|---|---|---|
| Cuotas vencidas | 2026-10-31 | 1,180,000,000 | 1,250,000,000 | otro corte |
| Compradores activos | 2026-10-31 | 84,200 | 84,200 | coincide |
| Ventas escrituradas | 2026-10-31 | 9,520,000,000 | 9,400,000,000 | distinta |
| Margen de obra | 2026-10-31 | 3,400,000,000 | 3,400,000,000 | coincide |
| Recaudo de cuotas iniciales | 2026-10-31 | 5,100,000,000 | 5,000,000,000 | distinta |
| Avance de obra facturado | 2026-10-31 | 7,600,000,000 | 7,800,000,000 | otro corte |
| Costo por unidad vendida | 2026-10-31 | 185,000 | 185,000 | coincide |
| Índice de satisfacción | 2026-10-31 | 8.1 | — | sin fuente |
| Índice de rotación del inventario de unidades | 2026-10-31 | 4.2 | — | sin fuente |

Cuál cifra es la correcta lo decide quien firma el informe: aquí se dice cuál no coincide con su fuente.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-informes/informe_junta_2026-10.pdf`
- `30-calidad/cifras_fuente.xlsx`
- Fuentes técnicas: F-01, F-02 (families/criterio-cdo/FUENTES.es.md)

---
Reporte completo: `calidad/2026-11/reporte-figure-check.md`. Corrida registrada como `2026-11-25-figure-check-1`.

Dos observaciones sobre este resumen:
- Lo que mostré arriba es una versión condensada de la tabla de señales del reporte del motor. El archivo `corridas/salida-figure-check.md` guarda la introducción y el reporte original completo, no esta versión.
- Los montos de diferencia (120,000,000 y 100,000,000) y los cortes vienen tal cual del motor.