# /criterio-resilience:continuity-tests 

Tres pruebas pasaron su fecha: la de recuperación del centro de datos alterno y las restauraciones del correo corporativo y de la base de clientes. Esta última no tiene ninguna prueba registrada. Qué hacer con ellas es de una persona.

# Las pruebas de continuidad · Banco del Canal Sintético · periodo 2026-10

**Entidad:** Banco del Canal Sintético (15566543222013) · **Fecha de corte:** 2026-10-15 · **Agente:** Amparo, versión 1.6.0

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | `continuity_test_overdue` | Recuperación del centro de datos alterno: la última prueba es del 2026-02-20; tocaba el 2026-08-19 | Jefe de infraestructura | 57 | `00-referencia/calendario-continuidad.csv` fila 3 · `90-continuidad/prueba_recuperacion-del-centro-de-datos-alterno_2026-02-20.pdf` |
| 2 | `restore_test_overdue` | Restauración del correo corporativo: la última prueba es del 2026-06-20; tocaba el 2026-09-18 | Jefe de infraestructura | 27 | `00-referencia/calendario-continuidad.csv` fila 5 · `90-continuidad/prueba_restauracion-del-correo-corporativo_2026-06-20.pdf` |
| 3 | `restore_test_overdue` | Restauración de la base de clientes: ninguna prueba registrada; el calendario pide una cada 180 días | Jefe de infraestructura | — | `00-referencia/calendario-continuidad.csv` fila 6 |

## El resultado

| Prueba | Tipo | Sistema | Cada | Última | Resultado | Tocaba |
|---|---|---|---|---|---|---|
| Plan de continuidad del negocio | continuidad | Toda la entidad | 365 días | 2026-03-15 | exitosa | 2027-03-15 |
| Recuperación del centro de datos alterno | recuperación | Centro de datos | 180 días | 2026-02-20 | exitosa | 2026-08-19 |
| Restauración del core bancario | restauración | Core bancario | 90 días | 2026-08-01 | con observaciones | 2026-10-30 |
| Restauración del correo corporativo | restauración | Correo corporativo | 90 días | 2026-06-20 | exitosa | 2026-09-18 |
| Restauración de la base de clientes | restauración | Base de clientes | 180 días | — | — | — |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión (credencial o llave)
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión (llave, credencial o respaldo)
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión (llave, credencial o respaldo)

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/calendario-continuidad.csv`
- `90-continuidad/prueba_recuperacion-del-centro-de-datos-alterno_2026-02-20.pdf`
- `90-continuidad/prueba_restauracion-del-correo-corporativo_2026-06-20.pdf`

La corrida quedó registrada como `2026-10-15-continuity-tests-1`. Los términos ya estaban vigentes (versión 1.6, aceptada con la 1.6.0), así que no hubo nada que registrar a nombre de José Francisco Ñáñez. Corrí todo con `--today 2026-10-15`.

Dos cosas sobre cómo quedó el archivo de la corrida:
- **Texto agregado:** el párrafo inicial que va antes del encabezado es mío.
- **Reporte abreviado:** en `salida-continuity-tests.md` guardé el reporte completo del motor. Aquí lo mostré sin la columna "Monto" y sin la línea "Procesado", así que ese archivo es más completo que lo que ves arriba.