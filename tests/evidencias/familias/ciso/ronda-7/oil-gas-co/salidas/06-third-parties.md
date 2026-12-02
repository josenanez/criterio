# /criterio-security:third-parties 

Dos terceros críticos tienen la evaluación de seguridad vencida o no tienen ninguna. La decisión sobre qué hacer con cada uno es de una persona.

# Los terceros críticos · Operadora de Campos del Llano Sintética · periodo 2026-10

**Entidad:** Operadora de Campos del Llano Sintética (900555812) · **Fecha de corte:** 2026-10-15 · **Agente:** Alexis, versión 1.8.0 · **Comando:** `third-parties`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Evaluación vencida (`third_party_assessment_overdue`) | Mesa de Ayuda Externa: la última evaluación es del 2025-09-30; tocaba el 2026-09-30 | 15 | `00-referencia/terceros.csv` fila 4 · `30-terceros/evaluacion_mesa-de-ayuda-externa_2025-09-30.pdf, p. 1` |
| 2 | Sin evaluación (`third_party_assessment_overdue`) | Centro de Datos Alterno: tercero crítico sin ninguna evaluación registrada; el registro pide una cada 365 días | — | `00-referencia/terceros.csv` fila 6 |

## El resultado

| Tercero | Servicio | Crítico | Cada | Última evaluación | Resultado | Tocaba |
|---|---|---|---|---|---|---|
| Nube Andina Servicios | infraestructura en la nube | sí | 365 días | 2026-02-10 | sin hallazgos | 2027-02-10 |
| Pasarela de Pagos Sintética | procesamiento de pagos | sí | 365 días | 2025-11-20 | con observaciones | 2026-11-20 |
| Mesa de Ayuda Externa | soporte a usuarios | sí | 365 días | 2025-09-30 | sin hallazgos | 2026-09-30 |
| Papelería del Centro | insumos de oficina | no | 365 días | — | — | — |
| Centro de Datos Alterno | sitio de recuperación | sí | 365 días | — | — | — |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión; por su nombre es una credencial o una llave.
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión; .pem es una llave, una credencial o un respaldo.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión; .zip es una llave, una credencial o un respaldo.

## Las preguntas que hizo

Todas se respondieron con la respuesta sugerida, porque la sesión no tenía interfaz:

- Carpeta de la entidad: `seguridad/900555812-operadora-de-campos-del-llano-sintetica`, la única candidata.
- Entidad: Operadora de Campos del Llano Sintética, NIT 900555812, Colombia.
- Periodo: 2026-10.
- Columnas de las tablas: se reconocen por omisión.
- Carpeta de estado: `estado-seguridad/900555812-operadora-de-campos-del-llano-sintetica`.
- Términos 1.6: aceptados por José Francisco Ñáñez, 2026-10-15.
- Marca `_CRITERIO_SEGURIDAD.txt`: sí.
- Revisión diaria (reloj): no se creó, porque nadie la pidió de forma explícita.

## Fuentes

- `00-referencia/terceros.csv`
- `30-terceros/evaluacion_mesa-de-ayuda-externa_2025-09-30.pdf, p. 1`

La corrida quedó registrada como `2026-10-15-third-parties-1`. La salida completa está en `estado-seguridad/900555812-operadora-de-campos-del-llano-sintetica/corridas/salida-third-parties.md`.

Dos cosas sobre la entrega:

- **Reporte del motor:** el motor lo escribió en `<estado>/seguridad/2026-10/reporte-third-parties.md`. No verifiqué ese archivo. Lo que mostré arriba salió de la salida del comando.
- **Resumen:** lo condensé en este mensaje. El texto completo, sin recortes, está en el archivo de la corrida.