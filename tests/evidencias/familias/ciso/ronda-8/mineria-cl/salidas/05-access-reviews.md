# /criterio-security:access-reviews 

Dos de los cuatro sistemas tienen la revisión de accesos vencida o sin ninguna. Los términos 1.6 ya estaban vigentes, así que no hizo falta registrar la aceptación otra vez.

# Las revisiones de acceso · Minera del Desierto de Atacama (sintética) · periodo 2026-10

**Entidad:** Minera del Desierto de Atacama (sintética) (766123458) · **Fecha de corte:** 2026-10-15 · **Agente:** Alexis, versión 1.8.0 · **Comando:** `access-reviews`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | `access_review_overdue` | **Directorio activo:** la última revisión es del 2026-06-30 y tocaba el 2026-09-28. | Jefe de seguridad de la información | 17 | `00-referencia/sistemas.csv` fila 4 · `20-accesos/revision-accesos_directorio-activo_2026-06-30.pdf, p. 1` |
| 2 | `access_review_overdue` | **Portal de clientes:** no hay ninguna revisión registrada, y la tabla pide una cada 180 días. | Jefe de seguridad de la información | — | `00-referencia/sistemas.csv` fila 5 |

## El resultado

| Sistema | Cada | Última revisión | Tocaba | Responsable |
|---|---|---|---|---|
| Sistema de control de la planta concentradora | 90 días | 2026-08-10 | 2026-11-08 | Jefe de seguridad de la información |
| Correo corporativo | 180 días | 2026-05-02 | 2026-10-29 | Jefe de seguridad de la información |
| Directorio activo | 90 días | 2026-06-30 | 2026-09-28 | Jefe de seguridad de la información |
| Portal de clientes | 180 días | — | — | Jefe de seguridad de la información |

## Lo que no se pudo procesar

Tres archivos quedaron excluidos por omisión, porque por su nombre o su extensión son una credencial, una llave o un respaldo. No se abrieron.
- `00-referencia/credenciales-vpn.txt`
- `10-controles/A.8.24_certificados/servidor-web.pem`
- `90-continuidad/respaldo-correo-2026-06-20.zip`

## Las preguntas que hizo

En esta sesión sin interfaz tomó las respuestas sugeridas:
- **Carpeta de la entidad:** seguridad/766123458-minera-del-desierto-de-atacama-sintetica.
- **Entidad, identificación fiscal y país:** Minera del Desierto de Atacama (sintética), 766123458, CL.
- **Periodo:** 2026-10.
- **Columnas de la declaración, sistemas, terceros y riesgos:** las que reconoce el motor, sin mapeo.
- **Dónde guardar lo que encuentra:** `estado-seguridad/766123458-minera-del-desierto-de-atacama-sintetica`.
- **Términos 1.6:** sí, aceptados por José Francisco Ñáñez el 2026-10-15.
- **Marcar la carpeta con `_CRITERIO_SEGURIDAD.txt`:** sí.
- **Programar la tarea diaria:** no, porque sin un sí explícito no se programa.

## Fuentes
- `00-referencia/sistemas.csv`
- `20-accesos/revision-accesos_directorio-activo_2026-06-30.pdf, p. 1`

La salida completa quedó en `corridas/salida-access-reviews.md`. La corrida quedó registrada como `2026-10-15-access-reviews-1`, con 8 hallazgos.