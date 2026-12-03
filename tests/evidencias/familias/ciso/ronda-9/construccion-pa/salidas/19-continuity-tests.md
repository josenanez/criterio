# /criterio-resilience:continuity-tests 

Hay tres pruebas vencidas o sin hacer: una de recuperación y dos de restauración. Quién las ejecuta y cuándo es decisión de una persona.

# Las pruebas de continuidad · Constructora del Istmo Sintética · periodo 2026-10

**Entidad:** Constructora del Istmo Sintética (15577890122017) · **Fecha de corte:** 2026-10-15 · **Agente:** Amparo, versión 2.0.1

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | Prueba de continuidad o recuperación vencida (`continuity_test_overdue`) | Recuperación del centro de datos alterno: la última prueba es del 2026-02-20; tocaba el 2026-08-19 | Jefe de infraestructura | 57 | `00-referencia/calendario-continuidad.xlsx` fila 3 · `90-continuidad/prueba_recuperacion-del-centro-de-datos-alterno_2026-02-20.pdf` |
| 2 | Prueba de restauración vencida (`restore_test_overdue`) | Restauración del correo corporativo: la última prueba es del 2026-06-20; tocaba el 2026-09-18 | Jefe de infraestructura | 27 | `00-referencia/calendario-continuidad.xlsx` fila 5 · `90-continuidad/prueba_restauracion-del-correo-corporativo_2026-06-20.pdf` |
| 3 | Prueba de restauración sin ninguna registrada (`restore_test_overdue`) | Restauración de la base de clientes: el calendario pide una cada 180 días | Jefe de infraestructura | — | `00-referencia/calendario-continuidad.xlsx` fila 6 |

## El resultado

| Prueba | Tipo | Sistema | Cada | Última | Resultado | Tocaba |
|---|---|---|---|---|---|---|
| Plan de continuidad del negocio | continuidad | Toda la entidad | 365 días | 2026-03-15 | exitosa | 2027-03-15 |
| Recuperación del centro de datos alterno | recuperación | Centro de datos | 180 días | 2026-02-20 | exitosa | 2026-08-19 |
| Restauración del sistema de gestión de obras | restauración | Sistema de gestión de obras | 90 días | 2026-08-01 | con observaciones | 2026-10-30 |
| Restauración del correo corporativo | restauración | Correo corporativo | 90 días | 2026-06-20 | exitosa | 2026-09-18 |
| Restauración de la base de clientes | restauración | Base de clientes | 180 días | — | — | — |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido, por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido, .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido, .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/calendario-continuidad.xlsx`
- `90-continuidad/prueba_recuperacion-del-centro-de-datos-alterno_2026-02-20.pdf`
- `90-continuidad/prueba_restauracion-del-correo-corporativo_2026-06-20.pdf`

La corrida quedó registrada como `2026-10-15-continuity-tests-1`.

Dos notas sobre cómo la corrí:
- Los términos ya estaban vigentes (versión 1.6, aceptada con la 2.0.1), así que no registré una aceptación nueva.
- Mostré el reporte con los textos de señal abreviados. El archivo guardado en `corridas/salida-continuity-tests.md` es el reporte completo del motor, con las tres líneas de aviso que puse antes del encabezado. No es idéntico a lo que muestro aquí.