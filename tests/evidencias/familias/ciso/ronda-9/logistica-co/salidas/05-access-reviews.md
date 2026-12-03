# /criterio-security:access-reviews 

Dos de los cuatro sistemas tienen la revisión de accesos vencida o sin hacer. Los términos 1.6 estaban vigentes y quedaron registrados a nombre de José Francisco Ñáñez, 2026-10-15. Pasé `--today 2026-10-15` al motor en cada llamada que lo acepta.

Este es el reporte que dejó el motor, tal cual, en `seguridad/2026-10/reporte-access-reviews.md`:

# Las revisiones de acceso · Operador Logístico del Caribe Sintético · periodo 2026-10

**Entidad:** Operador Logístico del Caribe Sintético (901999456) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.0.1 · **Comando:** `access-reviews`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La revisión de accesos de un sistema pasó su fecha, o no hay ninguna (`access_review_overdue`) | Directorio activo: la última revisión de accesos es del 2026-06-30; tocaba el 2026-09-28 | — | Jefe de seguridad de la información | 17 | `00-referencia/sistemas.csv` fila 4 · `20-accesos/revision-accesos_directorio-activo_2026-06-30.pdf, p. 1` |
| 2 | La revisión de accesos de un sistema pasó su fecha, o no hay ninguna (`access_review_overdue`) | Portal de clientes: ninguna revisión de accesos registrada; la tabla pide una cada 180 días | — | Jefe de seguridad de la información | — | `00-referencia/sistemas.csv` fila 5 |

## El resultado

| Sistema | Cada | Última revisión | Tocaba | Responsable |
|---|---|---|---|---|
| Sistema de gestión de bodegas | 90 días | 2026-08-10 | 2026-11-08 | Jefe de seguridad de la información |
| Correo corporativo | 180 días | 2026-05-02 | 2026-10-29 | Jefe de seguridad de la información |
| Directorio activo | 90 días | 2026-06-30 | 2026-09-28 | Jefe de seguridad de la información |
| Portal de clientes | 180 días | — | — | Jefe de seguridad de la información |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

- ¿Es esta la carpeta de seguridad de la entidad? → Sí: seguridad/901999456-operador-logistico-del-caribe-sintetico (única candidata, respuesta sugerida en sesión de prueba sin interfaz)
- ¿Entidad, identificación fiscal y país? → Operador Logístico del Caribe Sintético, NIT 901999456, Colombia (tomado del nombre de la carpeta; respuesta sugerida)
- ¿Periodo? → 2026-10 (respuesta sugerida a partir de la fecha de la prueba)
- ¿Columnas de la tabla de sistemas, del registro de terceros y del registro de riesgos? → Las reconocidas por su nombre: sistema, revision_dias; tercero, critico, evaluacion_dias; riesgo, decision, aceptado_por, revision. Sin mapeo en columns (respuesta sugerida)
- ¿Dónde se guarda lo que se encuentra? → estado-seguridad/901999456-operador-logistico-del-caribe-sintetico (respuesta sugerida)
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-15
- ¿Dejo la marca _CRITERIO_SEGURIDAD.txt en la carpeta? → Sí (respuesta sugerida)

## Fuentes

- `00-referencia/sistemas.csv`
- `20-accesos/revision-accesos_directorio-activo_2026-06-30.pdf, p. 1`

La corrida quedó registrada como `2026-10-15-access-reviews-1`. Escribí la salida entera en `corridas/salida-access-reviews.md`, copiada del reporte del motor, y el motor contó 8 hallazgos.