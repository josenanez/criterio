# /criterio-security:third-parties 

Dos de los cuatro terceros críticos de Minera del Desierto de Atacama (sintética) tienen la evaluación de seguridad vencida o sin ninguna, con corte al 2026-10-15. El motor registró la corrida como `2026-10-15-third-parties-1`.

# Los terceros críticos · Minera del Desierto de Atacama (sintética) · periodo 2026-10

**Entidad:** Minera del Desierto de Atacama (sintética) (766123458) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 1.8.0 · **Comando:** `third-parties`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Evaluación de un tercero crítico vencida (`third_party_assessment_overdue`) | Mesa de Ayuda Externa: la última evaluación es del 2025-09-30; tocaba el 2026-09-30 | 15 | `00-referencia/terceros.csv` fila 4 · `30-terceros/evaluacion_mesa-de-ayuda-externa_2025-09-30.pdf, p. 1` |
| 2 | Tercero crítico sin ninguna evaluación (`third_party_assessment_overdue`) | Centro de Datos Alterno: sin evaluación de seguridad registrada; el registro pide una cada 365 días | — | `00-referencia/terceros.csv` fila 6 |

## El resultado

| Tercero | Servicio | Crítico | Cada | Última evaluación | Resultado | Tocaba |
|---|---|---|---|---|---|---|
| Nube Andina Servicios | infraestructura en la nube | sí | 365 días | 2026-02-10 | sin hallazgos | 2027-02-10 |
| Pasarela de Pagos Sintética | procesamiento de pagos | sí | 365 días | 2025-11-20 | con observaciones | 2026-11-20 |
| Mesa de Ayuda Externa | soporte a usuarios | sí | 365 días | 2025-09-30 | sin hallazgos | 2026-09-30 |
| Papelería del Centro | insumos de oficina | no | 365 días | — | — | — |
| Centro de Datos Alterno | sitio de recuperación | sí | 365 días | — | — | — |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión (por su nombre es una credencial o una llave).
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión (.pem es una llave, una credencial o un respaldo).
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión (.zip es una llave, una credencial o un respaldo).

## Las preguntas que hizo

Esta sesión no tenía interfaz, así que el motor tomó la respuesta sugerida en cada pregunta:

- Carpeta de la entidad: `seguridad/766123458-minera-del-desierto-de-atacama-sintetica`, la única candidata.
- Entidad, identificación fiscal y país: Minera del Desierto de Atacama (sintética), 766123458, CL, a partir del nombre de la carpeta.
- Periodo: 2026-10, a partir de la fecha de la prueba.
- Columnas de la declaración, sistemas, terceros y riesgos: las que reconoce el motor, sin mapeo.
- Carpeta de estado: `estado-seguridad/766123458-minera-del-desierto-de-atacama-sintetica`.
- Términos 1.6: aceptados por José Francisco Ñáñez el 2026-10-15.
- Marca `_CRITERIO_SEGURIDAD.txt` en la carpeta: sí.
- Tarea diaria (reloj): no, porque no hubo un sí explícito.

## Fuentes

- `00-referencia/terceros.csv`
- `30-terceros/evaluacion_mesa-de-ayuda-externa_2025-09-30.pdf, p. 1`

El reporte quedó en `estado-seguridad/766123458-minera-del-desierto-de-atacama-sintetica/seguridad/2026-10/reporte-third-parties.md`. Lo que le mostré a la persona, entero, está en `corridas/salida-third-parties.md` de esa misma carpeta de estado.