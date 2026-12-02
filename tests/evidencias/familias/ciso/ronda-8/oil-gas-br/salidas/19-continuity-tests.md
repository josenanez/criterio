# /criterio-resilience:continuity-tests 

Tres pruebas están vencidas: una de recuperación y dos de restauración. Una de las dos restauraciones nunca se probó.

# Las pruebas de continuidad · Petroleira da Bacia de Santos (sintética) · periodo 2026-10

**Entidad:** Petroleira da Bacia de Santos (sintética) (45678912000155) · **Fecha de corte:** 2026-10-15 · **Agente:** Amparo, versión 1.8.0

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
| Restauración del scada das plataformas | restauración | SCADA das plataformas | 90 días | 2026-08-01 | con observaciones | 2026-10-30 |
| Restauración del correo corporativo | restauración | Correo corporativo | 90 días | 2026-06-20 | exitosa | 2026-09-18 |
| Restauración de la base de clientes | restauración | Base de clientes | 180 días | — | — | — |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión (credencial o llave).
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión (llave, credencial o respaldo).
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión (llave, credencial o respaldo).

## Las preguntas que hizo

- ¿Las horas de contención por severidad son crítica 4, alta 24, media 72 y baja 168, y la revisión posterior se hace dentro de 15 días calendario del cierre? → Sí, según `00-referencia/politica-respuesta-incidentes.docx`, secciones 5 y 7 (sesión sin interfaz: respuesta sugerida por el documento).
- ¿La matriz de notificaciones de `00-referencia/matriz-notificaciones.xlsx` es la vigente, con sus columnas tal como están? → Sí, tal como está (sesión sin interfaz: respuesta sugerida por el documento).
- ¿El calendario de continuidad es `00-referencia/calendario-continuidad.csv`, con sus columnas tal como están? → Sí, tal como está (sesión sin interfaz: respuesta sugerida por el documento).

## Fuentes

- `00-referencia/calendario-continuidad.csv`
- `90-continuidad/prueba_recuperacion-del-centro-de-datos-alterno_2026-02-20.pdf`
- `90-continuidad/prueba_restauracion-del-correo-corporativo_2026-06-20.pdf`

Qué se hace con estas pruebas lo decide una persona. Yo no ejecuto pruebas ni restauraciones.

Los términos ya estaban vigentes. El motor los mostró como aceptados en la versión 1.8.0, así que no registré ninguna aceptación nueva a nombre de José Francisco Ñáñez.

Dejé la corrida registrada. La salida mostrada está en `estado-seguridad/45678912000155-petroleira-da-bacia-de-santos-sintetica/corridas/salida-continuity-tests.md`. El registro es `2026-10-15-continuity-tests-1`, con 9 hallazgos.

El texto que va antes del encabezado de esa salida no es exactamente el de arriba. En el archivo dice «Todo lo de abajo lo calculó el motor.» y aquí lo acorté.