# /criterio-security:third-parties 

Dos terceros críticos tienen la evaluación de seguridad vencida o sin ninguna.

# Los terceros críticos · Constructora del Istmo Sintética · periodo 2026-10

**Fecha de corte:** 2026-10-15 · **Agente:** Alexis, versión 2.0.1 · **Comando:** `third-parties`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Evaluación vencida (`third_party_assessment_overdue`) | Mesa de Ayuda Externa: la última evaluación es del 2025-09-30 y tocaba el 2026-09-30 | 15 | `00-referencia/terceros.csv` fila 4 · `30-terceros/evaluacion_mesa-de-ayuda-externa_2025-09-30.pdf, p. 1` |
| 2 | Sin evaluación (`third_party_assessment_overdue`) | Centro de Datos Alterno: tercero crítico sin ninguna evaluación registrada, y el registro pide una cada 365 días | — | `00-referencia/terceros.csv` fila 6 |

## El resultado

| Tercero | Servicio | Crítico | Cada | Última evaluación | Resultado | Tocaba |
|---|---|---|---|---|---|---|
| Nube Andina Servicios | infraestructura en la nube | sí | 365 días | 2026-02-10 | sin hallazgos | 2027-02-10 |
| Pasarela de Pagos Sintética | procesamiento de pagos | sí | 365 días | 2025-11-20 | con observaciones | 2026-11-20 |
| Mesa de Ayuda Externa | soporte a usuarios | sí | 365 días | 2025-09-30 | sin hallazgos | 2026-09-30 |
| Papelería del Centro | insumos de oficina | no | 365 días | — | — | — |
| Centro de Datos Alterno | sitio de recuperación | sí | 365 días | — | — | — |

## Lo que no se pudo procesar

Estos tres archivos están excluidos por omisión, porque son credenciales, llaves o respaldos. No se abrieron.
- `00-referencia/credenciales-vpn.txt`
- `10-controles/A.8.24_certificados/servidor-web.pem`
- `90-continuidad/respaldo-correo-2026-06-20.zip`

## Las preguntas que hizo

Las respondí con la respuesta sugerida, como pedía la sesión de prueba. En la aceptación de términos 1.6 el reporte registra a José Francisco Ñáñez.

## Fuentes

- `00-referencia/terceros.csv`
- `30-terceros/evaluacion_mesa-de-ayuda-externa_2025-09-30.pdf, p. 1`

---
El reporte completo está en `estado-seguridad/15577890122017-constructora-del-istmo-sintetica/seguridad/2026-10/reporte-third-parties.md`. La corrida quedó registrada como `2026-10-15-third-parties-1`.

Resumí en esta respuesta las preguntas y los términos. El archivo `salida-third-parties.md`, en cambio, lleva el reporte íntegro del motor.