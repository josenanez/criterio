# /criterio-security:third-parties 

Dos terceros críticos tienen la evaluación de seguridad vencida o sin ninguna; el detalle está en el reporte.

# Los terceros críticos · Operador Logístico del Caribe Sintético · periodo 2026-10

**Entidad:** Operador Logístico del Caribe Sintético (901999456) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.0.1 · **Comando:** `third-parties`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | La evaluación de un tercero crítico pasó su fecha (`third_party_assessment_overdue`) | Mesa de Ayuda Externa: la última evaluación es del 2025-09-30; tocaba el 2026-09-30 | 15 | `00-referencia/terceros.csv` fila 4 · `30-terceros/evaluacion_mesa-de-ayuda-externa_2025-09-30.pdf, p. 1` |
| 2 | Sin ninguna evaluación (`third_party_assessment_overdue`) | Centro de Datos Alterno: tercero crítico sin evaluación registrada; el registro pide una cada 365 días | — | `00-referencia/terceros.csv` fila 6 |

## El resultado

| Tercero | Servicio | Crítico | Cada | Última evaluación | Resultado | Tocaba |
|---|---|---|---|---|---|---|
| Nube Andina Servicios | infraestructura en la nube | sí | 365 días | 2026-02-10 | sin hallazgos | 2027-02-10 |
| Pasarela de Pagos Sintética | procesamiento de pagos | sí | 365 días | 2025-11-20 | con observaciones | 2026-11-20 |
| Mesa de Ayuda Externa | soporte a usuarios | sí | 365 días | 2025-09-30 | sin hallazgos | 2026-09-30 |
| Papelería del Centro | insumos de oficina | no | 365 días | — | — | — |
| Centro de Datos Alterno | sitio de recuperación | sí | 365 días | — | — | — |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión (por su nombre es una credencial o una llave)
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión (.pem es una llave, una credencial o un respaldo)
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión (.zip es una llave, una credencial o un respaldo)

## Las preguntas que hizo

- ¿Es esta la carpeta de seguridad de la entidad? → Sí (única candidata; respuesta sugerida)
- ¿Entidad, identificación fiscal y país? → Operador Logístico del Caribe Sintético, NIT 901999456, Colombia (respuesta sugerida)
- ¿Periodo? → 2026-10 (respuesta sugerida)
- ¿Columnas de las tablas? → Las reconocidas por su nombre (respuesta sugerida)
- ¿Dónde se guarda lo que se encuentra? → `estado-seguridad/901999456-operador-logistico-del-caribe-sintetico` (respuesta sugerida)
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-15
- ¿Dejo la marca `_CRITERIO_SEGURIDAD.txt` en la carpeta? → Sí (respuesta sugerida)

## Fuentes

- `00-referencia/terceros.csv`
- `30-terceros/evaluacion_mesa-de-ayuda-externa_2025-09-30.pdf, p. 1`

La corrida quedó registrada como `2026-10-15-third-parties-1`. El reporte completo está en `estado-seguridad/901999456-operador-logistico-del-caribe-sintetico/seguridad/2026-10/reporte-third-parties.md`.