# /criterio-security:soa-status 

Un control aplicable no tiene responsable: A.8.24, Uso de la criptografía. Los demás controles aplicables sí tienen.

# La declaración de aplicabilidad · Autoridad de Catastro del Istmo (sintética) · periodo 2026-10

**Entidad:** Autoridad de Catastro del Istmo (sintética) (15578901222021) · **Fecha de corte:** 2026-10-15 · **Agente:** Alexis, versión 2.0.1 · **Comando:** `soa-status`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Un control aplicable no tiene responsable (`soa_control_unassigned`) | A.8.24 · Uso de la criptografía: aplicable y sin responsable en la declaración | `00-referencia/declaracion-aplicabilidad.csv` fila 14 |

## El resultado

| Control | Nombre | Aplicable | Estado | Responsable | Periodicidad |
|---|---|---|---|---|---|
| 5.1 | Políticas de seguridad de la información | sí | Implementado | Jefe de seguridad de la información | 366 días |
| 5.9 | Inventario de información y otros activos | sí | Implementado | Gerente de tecnología | 183 días |
| 5.15 | Control de acceso | sí | Implementado | Oficial de cumplimiento | 92 días |
| 5.18 | Derechos de acceso | sí | Implementado | Jefe de infraestructura | 92 días |
| 5.19 | Seguridad en las relaciones con proveedores | sí | Implementado | Jefe de seguridad de la información | 366 días |
| 5.24 | Preparación para la gestión de incidentes | sí | Implementado | Gerente de tecnología | 366 días |
| 5.30 | Preparación de las TIC para la continuidad | sí | Implementado | Oficial de cumplimiento | 366 días |
| 8.7 | Protección contra el malware | sí | Implementado | Jefe de infraestructura | 31 días |
| 8.8 | Gestión de las vulnerabilidades técnicas | sí | Implementado | Jefe de seguridad de la información | 31 días |
| 8.13 | Copias de seguridad de la información | sí | Implementado | Gerente de tecnología | 31 días |
| 8.15 | Registro de eventos | sí | Implementado | Oficial de cumplimiento | 31 días |
| 8.16 | Actividades de seguimiento | sí | Implementado | Jefe de infraestructura | 31 días |
| 8.24 | Uso de la criptografía | sí | Implementado | — | 366 días |
| 7.4 | Seguimiento de la seguridad física | no | — | — | — |
| 8.28 | Codificación segura | sí | En implementación | Gerente de tecnología | 366 días |

La declaración la aprueba una persona: aquí se dice qué control aplicable no tiene responsable.

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión, por su nombre es una credencial o una llave.
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión, .pem es una llave, una credencial o un respaldo.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión, .zip es una llave, una credencial o un respaldo.

## Las preguntas que hizo

Todas se respondieron con la respuesta sugerida. Incluyen la entidad, el periodo, las tablas de la carpeta de referencia y el registro de riesgos. La aceptación de los términos 1.6 quedó a nombre de José Francisco Ñáñez, con fecha 2026-10-15.

## Fuentes

- `00-referencia/declaracion-aplicabilidad.csv`

La salida quedó en `estado-seguridad/15578901222021-autoridad-de-catastro-del-istmo-sintetica/corridas/salida-soa-status.md`. La corrida quedó registrada como `2026-10-15-soa-status-1`.

Antes de correr el reporte, `terminos` ya mostraba los términos 1.6 como vigentes, aceptados en la versión 2.0.1. Por eso no corrí un registro nuevo. Las preguntas del reporte sí traen la aceptación a nombre de José Francisco Ñáñez.

En la salida guardada, el resumen de arriba va antes del encabezado. Aquí lo tomé del reporte del motor y no copié la tabla de preguntas entera.