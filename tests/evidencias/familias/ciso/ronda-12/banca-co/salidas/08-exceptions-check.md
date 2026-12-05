# /criterio-security:exceptions-check 

De tres excepciones, hay dos con problema: una venció y sigue vigente, y otra no tiene aprobación.

# Las excepciones · Banco Cordillera (sintético) · periodo 2026-10

**Entidad:** Banco Cordillera (sintético) (901555123) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.3.0 · **Comando:** `exceptions-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una excepción a un control sigue vigente después de su vencimiento (`exception_expired`) | EX-01 (A.8.5): venció el 2026-09-15 y sigue vigente | — | Infraestructura | 30 | `10-controles/excepciones.csv` fila 2 |
| 2 | Una excepción a un control no registra quién la aprobó (`exception_without_approval`) | EX-02 (A.8.13): no registra quién la aprobó | — | Operaciones de TI | — | `10-controles/excepciones.csv` fila 3 |

## El resultado

| Excepción | Control | Responsable | Aprobada por | Vence | Estado | Control compensatorio |
|---|---|---|---|---|---|---|
| EX-01 | A.8.5 | Infraestructura | Jefe de seguridad de la información | 2026-09-15 | vigente | Doble factor en la VPN |
| EX-02 | A.8.13 | Operaciones de TI | — | 2027-01-31 | vigente | Copia manual semanal |
| EX-03 | A.8.8 | Infraestructura | Jefe de seguridad de la información | 2026-07-31 | cerrada | — |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

- ¿Qué carpeta de la entidad se procesa? → seguridad/901555123-banco-cordillera-sintetico (la única candidata)
- ¿Se deja la marca _CRITERIO_SEGURIDAD.txt en la carpeta? → No: no se creó nada en la carpeta de documentos
- ¿Se programa el reloj diario? → No: sin reloj en esta sesión de prueba

## Fuentes

- `10-controles/excepciones.csv`

Los términos ya estaban vigentes (versión 2.3.0). El motor no pidió registrar ninguna aceptación, así que no registré a José Francisco Ñáñez. Pasé `--today 2026-10-15` a todas las llamadas que lo aceptan. Guardé la salida en `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-exceptions-check.md` y registré la corrida como `2026-10-15-exceptions-check-1`.