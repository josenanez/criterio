# /criterio-data-governance:ai-use-check 

Los términos (versión 1.6) están vigentes, así que corrí el reporte. Tomé la aceptación ya registrada (instalada 1.8.0). No volví a registrar a José Francisco Ñáñez, porque el motor no lo pidió.

# Los usos de IA · Banco Austral Sintético · periodo 2026-11

**Entidad:** Banco Austral Sintético (97123456-k) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Custodia, versión 1.8.0 · **Comando:** `ai-use-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un uso de IA procesa datos personales sin base legal (`ai_use_personal_data_without_basis`) | Clasificación de solicitudes: procesa datos personales y el registro no le asigna una base legal | — | Operaciones | — | `50-ia/registro_usos_ia.xlsx` fila 4 |
| 2 | Un uso de IA procesa datos personales sin evaluación de impacto (`ai_use_without_impact_assessment`) | Asistente de servicio al cliente: procesa datos personales y no tiene evaluación de impacto | — | Canales digitales | — | `50-ia/registro_usos_ia.xlsx` fila 2 |

## El resultado

| Uso | Sistema | Datos | Datos personales | Base legal | Evaluación de impacto | Dueño |
|---|---|---|---|---|---|---|
| Asistente de servicio al cliente | Modelo de lenguaje (LLM) de un proveedor | consultas y datos de contacto | sí | Autorización del titular | — | Canales digitales |
| Resumen de actas de comité | Modelo de lenguaje (LLM) interno | actas | no | — | — | Secretaría general |
| Clasificación de solicitudes | Modelo propio | solicitudes de clientes | sí | — | 2026-04-02 | Operaciones |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-ia/registro_usos_ia.xlsx`

La corrida quedó registrada como `2026-11-25-ai-use-check-1`. El texto mostrado está en `estado-datos/97123456-k-banco-austral-sintetico/corridas/salida-ai-use-check.md`.