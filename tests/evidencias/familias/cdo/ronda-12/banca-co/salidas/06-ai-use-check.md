# /criterio-data-governance:ai-use-check 

Los términos (versión 1.6) ya estaban aceptados por José Francisco Ñáñez el 2026-11-25, y la aceptación consta en la configuración. No hizo falta registrarla de nuevo. Corrí el reporte con corte 2026-11-25.

# Los usos de IA · Banco Cordillera Sintético · periodo 2026-11

**Entidad:** Banco Cordillera Sintético (901555777) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Custodia, versión 1.8.0 · **Comando:** `ai-use-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un uso de IA procesa datos personales sin base legal (`ai_use_personal_data_without_basis`) | Clasificación de solicitudes: procesa datos personales y el registro no le asigna una base legal | — | Operaciones | — | `50-ia/registro_usos_ia.xlsx` fila 4 |
| 2 | Un uso de IA no tiene dueño (`ai_use_without_owner`) | Resumen de actas de comité: el uso de IA no tiene dueño | — | — | — | `50-ia/registro_usos_ia.xlsx` fila 3 |

## El resultado

| Uso | Sistema | Datos | Datos personales | Base legal | Evaluación de impacto | Dueño |
|---|---|---|---|---|---|---|
| Asistente de servicio al cliente | Modelo de lenguaje (LLM) de un proveedor | consultas y datos de contacto | sí | Autorización del titular | 2026-05-10 | Canales digitales |
| Resumen de actas de comité | Modelo de lenguaje (LLM) interno | actas | no | — | — | — |
| Clasificación de solicitudes | Modelo propio | solicitudes de clientes | sí | — | 2026-04-02 | Operaciones |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-ia/registro_usos_ia.xlsx`

La salida quedó en `estado-datos/901555777-banco-cordillera-sintetico/corridas/salida-ai-use-check.md`. La corrida quedó registrada como `2026-12-05-ai-use-check-1`.

El motor puso el procesado en 2026-11-25 por la fecha de prueba. El registro de la corrida lleva la fecha real, 2026-12-05.