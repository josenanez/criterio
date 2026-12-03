# /criterio-security:access-reviews 

Dos de los cuatro sistemas tienen la revisión de accesos vencida o sin ninguna, según el reporte del motor con fecha de corte 2026-10-15. Los términos 1.6 ya estaban vigentes y no hubo que registrar la aceptación otra vez.

# Las revisiones de acceso · Autoridad de Catastro del Istmo (sintética) · periodo 2026-10

**Entidad:** Autoridad de Catastro del Istmo (sintética) (15578901222021) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.0.1 · **Comando:** `access-reviews`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | La revisión de accesos pasó su fecha (`access_review_overdue`) | Directorio activo: la última revisión es del 2026-06-30; tocaba el 2026-09-28 | Jefe de seguridad de la información | 17 | `00-referencia/sistemas.csv` fila 4 · `20-accesos/revision-accesos_directorio-activo_2026-06-30.pdf, p. 1` |
| 2 | No hay ninguna revisión de accesos (`access_review_overdue`) | Portal de clientes: ninguna registrada; la tabla pide una cada 180 días | Jefe de seguridad de la información | — | `00-referencia/sistemas.csv` fila 5 |

## El resultado

| Sistema | Cada | Última revisión | Tocaba | Responsable |
|---|---|---|---|---|
| Sistema de trámites catastrales | 90 días | 2026-08-10 | 2026-11-08 | Jefe de seguridad de la información |
| Correo corporativo | 180 días | 2026-05-02 | 2026-10-29 | Jefe de seguridad de la información |
| Directorio activo | 90 días | 2026-06-30 | 2026-09-28 | Jefe de seguridad de la información |
| Portal de clientes | 180 días | — | — | Jefe de seguridad de la información |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión; por su nombre es una credencial o una llave.
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión; .pem es una llave, una credencial o un respaldo.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión; .zip es una llave, una credencial o un respaldo.

## Las preguntas que hizo

Todas se respondieron con la respuesta sugerida, sin interfaz:
- Carpeta de la entidad: única candidata.
- Entidad y país: Autoridad de Catastro del Istmo (sintética), 15578901222021, Panamá.
- Periodo: 2026-10.
- Declaración de aplicabilidad, tabla de sistemas, registro de terceros y registro de riesgos: columnas reconocidas por su nombre.
- Carpeta de estado y marca `_CRITERIO_SEGURIDAD.txt`: sí.
- Términos 1.6: sí, José Francisco Ñáñez, 2026-10-15.

## Fuentes

- `00-referencia/sistemas.csv`
- `20-accesos/revision-accesos_directorio-activo_2026-06-30.pdf, p. 1`

La salida completa quedó en `estado-seguridad/15578901222021-autoridad-de-catastro-del-istmo-sintetica/corridas/salida-access-reviews.md`. Ese archivo lleva delante una línea que dice que hay dos sistemas con la revisión vencida o sin ninguna. La corrida quedó registrada como `2026-10-15-access-reviews-1`, con 8 hallazgos.

El reporte lo escribió el motor y sus cifras y fechas se copiaron tal cual. No acepté ningún riesgo ni declaré cumplido ningún control. Las credenciales, las llaves y los respaldos no se abrieron.