# /criterio-treasury:treasury-setup finanzas/30717331598-operadora-de-vaca-muerta-sintetica

Soy Áurea. Pongo la caja, los pagos y la deuda al lado de su política, y te digo dónde no cuadran. No muevo dinero.

**Carpeta:** encontré una sola, `finanzas/30717331598-operadora-de-vaca-muerta-sintetica`. Ya tiene la marca de Clara y Tomás (Operadora de Vaca Muerta Sintética · CUIT 30717331598), su carpeta `00-referencia/`, 9 periodos y 1 presupuesto. Trabajo sobre ella.

**Respuestas que tomé de los documentos:**
- **Entidad y periodo:** Operadora de Vaca Muerta Sintética (30717331598), en ARS y con periodo 2026-09, igual que en la configuración de Clara.
- **Política de tesorería:** está en `00-referencia/politica-tesoreria.csv`.
- **Cuentas en otra moneda:** `pacifico-17302` está en USD. Lo saqué de la columna «Moneda» de su extracto.
- **Umbrales:** usé los de `config.example.json`: desviación del 10 %, vencimiento a 30 días y margen de covenant del 10 %. Son configuración, no norma.
- **Dónde guardo lo que encuentro:** en `estado-finanzas/30717331598-operadora-de-vaca-muerta-sintetica`, el mismo estado de Clara y Tomás.
- **Términos 1.6:** los aceptó José Francisco Ñáñez el 2026-10-06.
- **Marca:** la carpeta ya la tenía, así que no agregué otra.

Hay un punto que conviene mirar: el mínimo de caja de `pacifico-17302` en la política no dice en qué moneda está, y la cuenta está en USD.

## Listo — Operadora de Vaca Muerta Sintética · tesorería 2026-09

**Lo que miré:** 2 cuentas con extracto · programa de pagos sí · política sí · registro de deuda sí
**Términos:** aceptados para la versión 1.8.0 · comprobante en `.criterio/terminos/aceptacion-criterio-treasury-1.8.0-2026-10-06.md` y `.pdf`

# La posición de caja · Operadora de Vaca Muerta Sintética · periodo 2026-09

**Entidad:** Operadora de Vaca Muerta Sintética (30717331598) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `cash-position`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La posición en otra moneda, convertida con la tasa de la política, supera su límite (`fx_exposure_over_limit`) | la posición en USD equivale a 152.250.000.000,00 ARS, sobre el límite de 76.125.000.000,00 | 76.125.000.000,00 | — | — | `2026-09/20-bancos/pacifico-17302/extracto.pdf` fila 3 · `00-referencia/politica-tesoreria.csv` fila 7 |
| 2 | El saldo real de una cuenta se aparta de su proyección más del umbral (`cash_vs_forecast`) | pacifico-17302: saldo 105.000.000,00 contra 136.500.000,00 proyectado (-23,1) | 31.500.000,00 | — | — | `2026-09/20-bancos/pacifico-17302/extracto.pdf` fila 3 · `2026-09/60-tesoreria/flujo-proyectado.csv` fila 3 |

## El resultado

**Caja consolidada:** 152.266.717.750,00

| Cuenta | Moneda | Saldo | Según | Mínimo | Proyectado | Desviación % |
|---|---|---|---|---|---|---|
| andino-17301 | ARS | 16.717.750,00 | extracto | 4.858.875,00 | 16.717.750,00 | 0,00 |
| pacifico-17302 | USD | 105.000.000,00 | extracto | 49.000.000,00 | 136.500.000,00 | -23,08 |

| Moneda | Posición en moneda funcional | Límite |
|---|---|---|
| USD | 152.250.000.000,00 | 76.125.000.000,00 |

Áurea no mueve dinero ni entra a un portal bancario: procesa las exportaciones.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/politica-tesoreria.csv`
- `2026-09/20-bancos/pacifico-17302/extracto.pdf`
- `2026-09/60-tesoreria/flujo-proyectado.csv`

**Cuándo vuelvo:** cuando haya pagos programados en los próximos días, cuando una obligación entre en su ventana de vencimiento y una vez por semana. No dejé una revisión diaria programada, porque nadie dijo que sí. Se corre a mano con `/criterio-treasury:treasury-wake`.

El cálculo encontró además un covenant en riesgo. No sale en este reporte de caja; lo trae `/criterio-treasury:debt-watch`.

La configuración quedó en `.criterio/tesoreria/30717331598/config.json`. La corrida está registrada como `2026-10-06-treasury-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.