# /criterio-security:access-reviews 

De los cuatro sistemas, dos tienen la revisión de accesos vencida o sin hacer. Los términos ya estaban vigentes (1.6, aceptados en la 1.8.0), así que no los volví a registrar. Los demás datos de la corrida los tomé como respuesta sugerida y quedaron en el reporte.

# Las revisiones de acceso · Operadora de Campos del Llano Sintética · periodo 2026-10

**Entidad:** Operadora de Campos del Llano Sintética (900555812) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 1.8.0 · **Comando:** `access-reviews`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La revisión de accesos de un sistema pasó su fecha, o no hay ninguna (`access_review_overdue`) | Directorio activo: la última revisión de accesos es del 2026-06-30; tocaba el 2026-09-28 | — | Jefe de seguridad de la información | 17 | `00-referencia/sistemas.csv` fila 4 · `20-accesos/revision-accesos_directorio-activo_2026-06-30.pdf, p. 1` |
| 2 | La revisión de accesos de un sistema pasó su fecha, o no hay ninguna (`access_review_overdue`) | Portal de clientes: ninguna revisión de accesos registrada; la tabla pide una cada 180 días | — | Jefe de seguridad de la información | — | `00-referencia/sistemas.csv` fila 5 |

## El resultado

| Sistema | Cada | Última revisión | Tocaba | Responsable |
|---|---|---|---|---|
| SCADA de producción | 90 días | 2026-08-10 | 2026-11-08 | Jefe de seguridad de la información |
| Correo corporativo | 180 días | 2026-05-02 | 2026-10-29 | Jefe de seguridad de la información |
| Directorio activo | 90 días | 2026-06-30 | 2026-09-28 | Jefe de seguridad de la información |
| Portal de clientes | 180 días | — | — | Jefe de seguridad de la información |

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

- `00-referencia/sistemas.csv`
- `20-accesos/revision-accesos_directorio-activo_2026-06-30.pdf, p. 1`

La corrida quedó registrada como `2026-10-15-access-reviews-1`. La salida completa está en `corridas/salida-access-reviews.md`, dentro de la carpeta de estado.