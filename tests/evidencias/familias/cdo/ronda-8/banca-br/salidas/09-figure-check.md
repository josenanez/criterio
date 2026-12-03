# /criterio-data-quality:figure-check 

Corrí `figure-check` con corte 2026-11-25. Términos vigentes (versión 1.6, ya aceptada), así que no hizo falta registrar una aceptación nueva. De las 9 cifras del informe de junta de octubre 2026, 3 coinciden con su fuente y 6 requieren atención.

Quien firma el informe decide cuál cifra es la correcta. Aquí solo se señala dónde no hay coincidencia.

# Cada cifra contra su fuente · Banco Paulista Sintético · periodo 2026-11

**Entidad:** Banco Paulista Sintético (12345678000190) · **Fecha de corte:** 2026-11-25 · **Agente:** Ariadna 1.5.1 · **Comando:** `figure-check`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | No coincide con la fuente al mismo corte | «Receita líquida»: el informe trae 9,520,000,000 y la fuente 9,400,000,000 al 2026-10-31. Diferencia de 120,000,000, más allá de la tolerancia del 0.5 % | `30-calidad/cifras-fonte.xlsx` fila 6 |
| 2 | No coincide con la fuente al mismo corte | «Depósitos»: el informe trae 5,100,000,000 y la fuente 5,000,000,000 al 2026-10-31. Diferencia de 100,000,000, más allá de la tolerancia del 0.5 % | `30-calidad/cifras-fonte.xlsx` fila 10 |
| 3 | Sin fuente | «Índice de satisfação»: 8.1 no tiene fuente en el linaje ni en las cifras de la fuente | `20-informes/informe_junta_2026-10.pdf` |
| 4 | Sin fuente | «Índice de rotatividade»: 4.2 no tiene fuente en el linaje ni en las cifras de la fuente | `20-informes/informe_junta_2026-10.pdf` |
| 5 | Otro corte | «Operações de crédito»: el informe declara el corte 2026-10-31, pero su cifra, 7,600,000,000, es la de la fuente al 2026-09-30 | `30-calidad/cifras-fonte.xlsx` fila 13 |
| 6 | Otro corte | «Carteira vencida»: el informe declara el corte 2026-10-31, pero su cifra, 1,180,000,000, es la de la fuente al 2026-09-30 | `30-calidad/cifras-fonte.xlsx` fila 3 |

## El resultado

Tolerancia de la política de datos: 0.5 %.

| Indicador | En el informe | En la fuente | Estado |
|---|---|---|---|
| Carteira vencida | 1,180,000,000 | 1,250,000,000 | otro corte |
| Clientes ativos | 84,200 | 84,200 | coincide |
| Receita líquida | 9,520,000,000 | 9,400,000,000 | distinta |
| Margem operacional | 3,400,000,000 | 3,400,000,000 | coincide |
| Depósitos | 5,100,000,000 | 5,000,000,000 | distinta |
| Operações de crédito | 7,600,000,000 | 7,800,000,000 | otro corte |
| Custo de aquisição | 185,000 | 185,000 | coincide |
| Índice de satisfação | 8.1 | — | sin fuente |
| Índice de rotatividade | 4.2 | — | sin fuente |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-informes/informe_junta_2026-10.pdf`
- `30-calidad/cifras-fonte.xlsx`
- Fuentes técnicas: F-01, F-02 (`families/criterio-cdo/FUENTES.es.md`)

**Registro de la corrida:** la salida quedó en `corridas/salida-figure-check.md` y la corrida se registró como `2026-11-25-figure-check-1`, con 14 hallazgos. Dentro de `estado-datos/12345678000190-banco-paulista-sintetico/`, el reporte completo está en `calidad/2026-11/reporte-figure-check.md`.