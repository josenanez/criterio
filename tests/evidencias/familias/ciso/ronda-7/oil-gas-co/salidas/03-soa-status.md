# /criterio-security:soa-status 

Un control aplicable no tiene responsable: A.8.24. Los términos 1.6 estaban vigentes, así que no hizo falta registrar la aceptación otra vez. El reporte y la corrida quedaron registrados.

# La declaración de aplicabilidad · Operadora de Campos del Llano Sintética · periodo 2026-10

**Entidad:** Operadora de Campos del Llano Sintética (900555812) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 1.8.0 · **Comando:** `soa-status`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un control aplicable no tiene responsable (`soa_control_unassigned`) | A.8.24 · Uso de la criptografía: aplicable y sin responsable en la declaración | — | — | — | `00-referencia/declaracion-aplicabilidad.xlsx` fila 14 |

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

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

- ¿Cuál es la carpeta de la entidad? → seguridad/900555812-operadora-de-campos-del-llano-sintetica (única candidata; sesión de prueba, respuesta sugerida)
- Entidad, identificación fiscal y país → Operadora de Campos del Llano Sintética, NIT 900555812, Colombia (del nombre de la carpeta; respuesta sugerida)
- ¿Qué periodo? → 2026-10 (fecha de la prueba; respuesta sugerida)
- ¿Las columnas de la declaración, de sistemas, de terceros y de riesgos se reconocen? → Sí, se toman por omisión; sin mapeo en columns (respuesta sugerida)
- ¿Dónde se guarda el estado? → estado-seguridad/900555812-operadora-de-campos-del-llano-sintetica (respuesta sugerida)
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-15
- ¿Marco la carpeta con _CRITERIO_SEGURIDAD.txt? → Sí (respuesta sugerida)
- ¿Programo la revisión diaria (reloj)? → No: sin respuesta explícita en una sesión sin interfaz, no se crea

## Fuentes

- `00-referencia/declaracion-aplicabilidad.xlsx`