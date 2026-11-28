# /criterio-risk-events:kri-check 

Los términos están vigentes. Registrar la aceptación de José Francisco Ñáñez no hizo falta, porque la versión instalada ya figura como aceptada.

# Cada indicador contra su umbral · Aseguradora de los Andes Sintética · periodo 2026-11

**Entidad:** Aseguradora de los Andes Sintética (96845678-0) · **Fecha de corte:** 2026-11-25 · **Agente:** Casandra, versión 1.2.0 · **Comando:** `kri-check`

## Lo que hay que atender

Los 7 indicadores clave no tienen valor en 2026-11 (`kri_not_reported`):

| # | Indicador | Responsable | Cita |
|---|---|---|---|
| 1 | KRI-01 · Transacciones fraudulentas por millón | Operaciones | `00-marco/indicadores_clave.xlsx` fila 2 |
| 2 | KRI-02 · Disponibilidad de los canales digitales | Tecnología | fila 3 |
| 3 | KRI-03 · Rotación del personal de crédito | Vicepresidencia de crédito | fila 4 |
| 4 | KRI-05 · Concentración de los depósitos en los 20 mayores | Tesorería | fila 5 |
| 5 | KRI-06 · Partidas sin conciliar a fin de mes | Tesorería | fila 6 |
| 6 | KRI-12 · Reclamos por cada 10.000 clientes | Mercadeo | fila 7 |
| 7 | KRI-22 · Cancelaciones de productos en el primer mes | Mercadeo | fila 8 |

## El resultado

| Indicador | Sentido | Alerta | Límite | Valor | Zona | Acción |
|---|---|---|---|---|---|---|
| KRI-01 | mayor es peor | 40 | 60 | — | sin valor | no |
| KRI-02 | menor es peor | 99.5 | 99 | — | sin valor | no |
| KRI-03 | mayor es peor | 8 | 12 | — | sin valor | no |
| KRI-05 | mayor es peor | 25 | 30 | — | sin valor | no |
| KRI-06 | mayor es peor | 5 | 10 | — | sin valor | no |
| KRI-12 | mayor es peor | 15 | 25 | — | sin valor | no |
| KRI-22 | mayor es peor | 10 | 15 | — | sin valor | no |

Los umbrales los fija el marco de apetito de la organización.

**Lo que no se pudo procesar:** nada, todo lo que llegó se procesó. **Preguntas que hice:** ninguna.

**Fuentes:** `00-marco/indicadores_clave.xlsx` y F-01 (`families/criterio-cro/FUENTES.es.md`).

La corrida quedó registrada como `2026-11-25-kri-check-1`, con 12 hallazgos según el motor. La salida está en `estado-riesgos/96845678-0-aseguradora-de-los-andes-sintetica/corridas/salida-kri-check.md`.

Esa salida es una copia del reporte del motor (`eventos/2026-11/reporte-kri-check.md`), no de este mensaje, que lo resume.