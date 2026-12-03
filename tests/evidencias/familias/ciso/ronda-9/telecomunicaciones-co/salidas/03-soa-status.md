# /criterio-security:soa-status 

Un control aplicable, el A.8.24 (Uso de la criptografía), no tiene responsable en la declaración. Los demás aplicables sí lo tienen.

# La declaración de aplicabilidad · Operador de Fibra del Pacífico Sintético · periodo 2026-10

**Entidad:** Operador de Fibra del Pacífico Sintético (901999123) · **Fecha de corte:** 2026-10-15 · **Agente:** Alexis, versión 2.0.1 · **Comando:** `soa-status`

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

La declaración la aprueba una persona: aquí solo se dice qué control aplicable no tiene responsable.

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión (por su nombre es una credencial o una llave).
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión (.pem es una llave, una credencial o un respaldo).
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión (.zip es una llave, una credencial o un respaldo).

## Las preguntas que hizo

Todas se respondieron con la respuesta sugerida, porque la sesión era de prueba y sin interfaz:

- Carpeta, entidad (NIT 901999123, Colombia), periodo (2026-10), columnas reconocidas y carpeta de estado: sí.
- Términos versión 1.6: aceptados a nombre de José Francisco Ñáñez, 2026-10-15.
- Marca `_CRITERIO_SEGURIDAD.txt` en la carpeta: sí.
- Tarea programada los días hábiles a las 7:00: no, porque no hubo un sí explícito.

## Fuentes

- `00-referencia/declaracion-aplicabilidad.csv`

La salida quedó en `estado-seguridad/901999123-operador-de-fibra-del-pacifico-sintetico/corridas/salida-soa-status.md`. La corrida quedó registrada como `2026-10-15-soa-status-1`, con 8 hallazgos.