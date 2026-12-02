# /criterio-remediation:closure-check 

Revisé cada cierre del registro contra su evidencia y salieron dos señales. Esto es para el responsable de auditoría, que es quien concluye. Yo no cierro ni valido nada.

# Cada cierre contra su evidencia · Instituto Departamental de Fomento Sintético · periodo 2026-11

**Entidad:** Instituto Departamental de Fomento Sintético (899999432) · **Fecha de corte:** 2026-11-24 · **Agente:** Remedios, versión 1.5.0 · **Comando:** `closure-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Cita |
|---|---|---|---|---|
| 1 | Plan cerrado sin la evidencia de su implementación o sin la validación de auditoría (norma 15.2) (`closure_without_evidence`) | H-21 · Conciliaciones bancarias sin firma del revisor: cerrado el 2025-10-20 sin la evidencia de su implementación (norma 15.2) | Tesorería | `30-seguimiento/registro_hallazgos.xlsx` fila 6 |
| 2 | La misma condición, en el mismo proceso, vuelve a aparecer después del cierre (`finding_repeated`) | H-01: la misma condición que H-20 en Subsidios, que se cerró el 2025-09-15 | — | `30-seguimiento/registro_hallazgos.xlsx` filas 3 y 2 |

## El resultado

| Hallazgo | Proceso | Estado | Evidencias |
|---|---|---|---|
| H-20 | Subsidios | Cerrado | 1 |
| H-21 | Tesorería | Cerrado | 0 |

| Vuelve | Antes | Proceso |
|---|---|---|
| H-01 | H-20 | Subsidios |

El cierre lo valida el auditor: aquí se dice cuál no tiene con qué sostenerse.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-seguimiento/registro_hallazgos.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cae/FUENTES.es.md)

Los términos ya estaban vigentes (versión 1.6, aceptada con la versión 1.5.0), así que no tuve que registrar la aceptación de José Francisco Ñáñez.

La salida está en `estado-auditoria/899999432-instituto-departamental-de-fomento-sintetico/corridas/salida-closure-check.md` y la corrida quedó registrada como `2026-11-24-closure-check-1`. El reporte está en `.../seguimiento/2026-11/reporte-closure-check.md`.