# /criterio-security:access-reviews 

Dos sistemas tienen la revisión de accesos vencida o sin hacer. Los términos (versión 1.6) están vigentes y quedaron a nombre de José Francisco Ñáñez, 2026-10-15.

# Las revisiones de acceso · Operador de Fibra del Pacífico Sintético · periodo 2026-10

**Entidad:** Operador de Fibra del Pacífico Sintético (901999123) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.0.1 · **Comando:** `access-reviews`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La revisión de accesos de un sistema pasó su fecha, o no hay ninguna (`access_review_overdue`) | Directorio activo: la última revisión de accesos es del 2026-06-30; tocaba el 2026-09-28 | — | Jefe de seguridad de la información | 17 | `00-referencia/sistemas.csv` fila 4 · `20-accesos/revision-accesos_directorio-activo_2026-06-30.pdf, p. 1` |
| 2 | La revisión de accesos de un sistema pasó su fecha, o no hay ninguna (`access_review_overdue`) | Portal de clientes: ninguna revisión de accesos registrada; la tabla pide una cada 180 días | — | Jefe de seguridad de la información | — | `00-referencia/sistemas.csv` fila 5 |

## El resultado

| Sistema | Cada | Última revisión | Tocaba | Responsable |
|---|---|---|---|---|
| Plataforma de aprovisionamiento de servicios | 90 días | 2026-08-10 | 2026-11-08 | Jefe de seguridad de la información |
| Correo corporativo | 180 días | 2026-05-02 | 2026-10-29 | Jefe de seguridad de la información |
| Directorio activo | 90 días | 2026-06-30 | 2026-09-28 | Jefe de seguridad de la información |
| Portal de clientes | 180 días | — | — | Jefe de seguridad de la información |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

- ¿La carpeta de la entidad es seguridad/901999123-operador-de-fibra-del-pacifico-sintetico (la única candidata)? → Sí (respuesta sugerida; sesión de prueba sin interfaz)
- ¿La entidad es Operador de Fibra del Pacífico Sintético, NIT 901999123, Colombia? → Sí (respuesta sugerida a partir del nombre de la carpeta; sesión de prueba sin interfaz)
- ¿El periodo es 2026-10? → Sí (respuesta sugerida a partir de la fecha de la prueba; sesión de prueba sin interfaz)
- ¿Las columnas reconocidas en la declaración de aplicabilidad, sistemas, terceros y registro de riesgos son las correctas? → Sí: el motor las reconoce por su nombre, sin mapeo en columns (respuesta sugerida; sesión de prueba sin interfaz)
- ¿Guardo lo que encuentro en estado-seguridad/901999123-operador-de-fibra-del-pacifico-sintetico? → Sí (respuesta sugerida; sesión de prueba sin interfaz)
- ¿Acepta los términos versión 1.6? → Sí, José Francisco Ñáñez, 2026-10-15
- ¿Dejo la marca _CRITERIO_SEGURIDAD.txt en la carpeta? → Sí (respuesta sugerida; sesión de prueba sin interfaz)
- ¿Creo una tarea programada los días hábiles a las 7:00? → No (sin sí explícito en una sesión sin interfaz: sin reloj)

## Fuentes

- `00-referencia/sistemas.csv`
- `20-accesos/revision-accesos_directorio-activo_2026-06-30.pdf, p. 1`

La corrida quedó registrada como `2026-10-15-access-reviews-1`. La salida completa está en `estado-seguridad/901999123-operador-de-fibra-del-pacifico-sintetico/corridas/salida-access-reviews.md`.