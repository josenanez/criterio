# /criterio-security:access-reviews 

Dos sistemas tienen la revisión de accesos fuera de plazo: Directorio activo, que está vencida, y Portal de clientes, que no tiene ninguna registrada.

# Las revisiones de acceso · Banco del Canal Sintético · periodo 2026-10

**Entidad:** Banco del Canal Sintético (15566543222013) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 1.6.0 · **Comando:** `access-reviews`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | `access_review_overdue` | Directorio activo: la última revisión de accesos es del 2026-06-30; tocaba el 2026-09-28 | Jefe de seguridad de la información | 17 | `00-referencia/sistemas.csv` fila 4 · `20-accesos/revision-accesos_directorio-activo_2026-06-30.pdf, p. 1` |
| 2 | `access_review_overdue` | Portal de clientes: ninguna revisión de accesos registrada; la tabla pide una cada 180 días | Jefe de seguridad de la información | — | `00-referencia/sistemas.csv` fila 5 |

## El resultado

| Sistema | Cada | Última revisión | Tocaba | Responsable |
|---|---|---|---|---|
| Core bancario | 90 días | 2026-08-10 | 2026-11-08 | Jefe de seguridad de la información |
| Correo corporativo | 180 días | 2026-05-02 | 2026-10-29 | Jefe de seguridad de la información |
| Directorio activo | 90 días | 2026-06-30 | 2026-09-28 | Jefe de seguridad de la información |
| Portal de clientes | 180 días | — | — | Jefe de seguridad de la información |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión (por su nombre es una credencial o una llave).
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión (.pem es una llave, una credencial o un respaldo).
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión (.zip es una llave, una credencial o un respaldo).

## Las preguntas que hizo

- ¿La entidad es Banco del Canal Sintético, RUC 15566543222013, Panamá, periodo 2026-10? → Sí, tomada de la carpeta y de la fecha de la prueba (sesión sin interfaz).
- ¿Las columnas de la declaración, la tabla de sistemas y el registro de terceros son las reconocidas por el motor? → Sí, se reconocieron sin mapeo (sesión sin interfaz).
- ¿Dejo la marca `_CRITERIO_SEGURIDAD.txt` en la carpeta? → Sí (respuesta sugerida, sesión sin interfaz).

## Fuentes

- `00-referencia/sistemas.csv`
- `20-accesos/revision-accesos_directorio-activo_2026-06-30.pdf, p. 1`

Dejé tres cosas fuera de este resumen y de lo que escribí:
- Lo que escribí en `salida-access-reviews.md` es el reporte completo. Aquí quité la columna "Monto", que venía vacía, y el aviso final sobre la frase inicial.
- El texto exacto de los términos no se volvió a mostrar. Ya estaban vigentes (versión 1.6, aceptada en 1.6.0), así que no registré ninguna aceptación nueva a nombre de José Francisco Ñáñez.
- El reporte del motor quedó en `<estado>/seguridad/2026-10/reporte-access-reviews.md`. La corrida quedó registrada como `2026-10-15-access-reviews-1`.

Con `--today 2026-10-15` el motor calculó los 17 días del Directorio activo. El Portal de clientes no tiene fecha base, así que no hay plazo que calcular.