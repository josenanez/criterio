# /criterio-security:soa-status 

Los términos 1.6 estaban vigentes. Corrí el reporte con fecha de corte 2026-10-15 y lo dejé registrado.

# La declaración de aplicabilidad · Minera del Desierto de Atacama (sintética) · periodo 2026-10

**Entidad:** Minera del Desierto de Atacama (sintética) (766123458) · **Fecha de corte:** 2026-10-15 · **Agente:** Alexis, versión 1.8.0 · **Comando:** `soa-status`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Un control aplicable no tiene responsable (`soa_control_unassigned`) | A.8.24 · Uso de la criptografía: aplicable y sin responsable en la declaración | `00-referencia/declaracion-aplicabilidad.xlsx` fila 14 |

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

- `00-referencia/credenciales-vpn.txt`: excluido por omisión (por su nombre es una credencial o una llave).
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión (.pem es una llave, una credencial o un respaldo).
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión (.zip es una llave, una credencial o un respaldo).

## Las preguntas que hizo

- Carpeta de la entidad: `seguridad/766123458-minera-del-desierto-de-atacama-sintetica` (sugerida, única candidata).
- Entidad, identificación fiscal y país: Minera del Desierto de Atacama (sintética), 766123458, CL.
- Periodo: 2026-10 (sugerida desde la fecha de la prueba).
- Columnas de la declaración, sistemas, terceros y riesgos: las que reconoce el motor, sin mapeo (sugerida).
- Dónde guardo lo que encuentro: `estado-seguridad/766123458-minera-del-desierto-de-atacama-sintetica` (sugerida).
- ¿Acepta los términos 1.6?: Sí, José Francisco Ñáñez, 2026-10-15.
- ¿Marco la carpeta con `_CRITERIO_SEGURIDAD.txt`?: Sí (sugerida).
- ¿Programo la tarea diaria (reloj)?: No, porque esta sesión no tiene interfaz y nadie lo confirmó.

## Fuentes

- `00-referencia/declaracion-aplicabilidad.xlsx`

---
La corrida quedó en `estado-seguridad/766123458-minera-del-desierto-de-atacama-sintetica/corridas/salida-soa-status.md`. Se registró como `2026-10-15-soa-status-1` con 8 hallazgos.