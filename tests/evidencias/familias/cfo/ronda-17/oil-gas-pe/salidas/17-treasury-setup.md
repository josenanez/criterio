# /criterio-treasury:treasury-setup finanzas/20770000018-gas-natural-del-cusco-sintetica

Soy Áurea. Comparo la caja, los pagos y la deuda con su política y te digo dónde no cuadran. No muevo dinero.

**Carpeta:** solo hay una candidata, `finanzas/20770000018-gas-natural-del-cusco-sintetica`, y ya está marcada con `_CRITERIO_FINANZAS.txt` (Gas Natural del Cusco (sintética), RUC 20770000018). Trae `00-referencia/`, 9 periodos y 1 presupuesto. La tomo y no hace falta marcarla otra vez.

- **Entidad y periodo:** Gas Natural del Cusco (sintética), RUC 20770000018. Trabajo sobre 2026-09 en PEN, como dice la configuración de Clara.
- **Política de tesorería:** está en `00-referencia/politica-tesoreria.csv`. Trae la caja mínima de cada cuenta y los aprobadores según el monto.
- **Cuentas en otra moneda:** ninguna. Los dos extractos traen la columna de moneda y los dos dicen PEN.
- **Umbrales:** uso los de la configuración de ejemplo: desviación de 10 %, ventana de vencimiento de 30 días y margen de covenant de 10 %. Son configuración, no norma.
- **Dónde guardo lo que encuentro:** `estado-finanzas/20770000018`, el mismo estado de Clara y Tomás.
- **Términos (1.6):** Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal
  Quedan aceptados por José Francisco Ñáñez el 2026-10-06.

## Listo — Gas Natural del Cusco (sintética) · tesorería 2026-09

**Lo que miré:** 2 cuentas con extracto · programa de pagos sí · política sí · registro de deuda sí
**Términos:** aceptados para la versión 1.8.0 (términos 1.6) · comprobante en `.criterio/terminos/aceptacion-criterio-treasury-1.8.0-2026-10-06.md` y `.pdf`

La cuenta andino-17901 cierra el periodo por debajo del mínimo que fija la política. El cálculo encontró además un firmante sin facultad y una obligación cerca de su vencimiento; esas dos se ven en `/criterio-treasury:payment-check` y `/criterio-treasury:debt-watch`.

# La posición de caja · Gas Natural del Cusco (sintética) · periodo 2026-09

**Entidad:** Gas Natural del Cusco (sintética) (20770000018) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `cash-position`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El saldo de una cuenta o de la caja consolidada queda por debajo del mínimo que fija la política (`cash_below_minimum`) | andino-17901: saldo 14,249.00 PEN, bajo el mínimo de 22,098.80 | 7,849.80 | — | — | `2026-09/20-bancos/andino-17901/extracto.xlsx` fila 16 · `00-referencia/politica-tesoreria.csv` fila 2 |

## El resultado

**Caja consolidada:** 164,249.00

| Cuenta | Moneda | Saldo | Según | Mínimo | Proyectado | Desviación % |
|---|---|---|---|---|---|---|
| andino-17901 | PEN | 14,249.00 | extracto | 22,098.80 | 14,249.00 | 0.00 |
| pacifico-17902 | PEN | 150,000.00 | extracto | 70,000.00 | 150,000.00 | 0.00 |

Áurea no mueve dinero ni entra a un portal bancario: procesa las exportaciones.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/politica-tesoreria.csv`
- `2026-09/20-bancos/andino-17901/extracto.xlsx`

**Cuándo vuelvo:** cuando haya pagos programados en los próximos días, cuando una obligación entre en su ventana de vencimiento y una vez por semana. No dejé reloj: es una sesión sin interfaz y la tarea programada solo se crea con un sí explícito. Para correrlo a mano: `/criterio-treasury:treasury-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.

---
La configuración quedó en `.criterio/tesoreria/20770000018/config.json` y la corrida quedó registrada como `2026-10-06-treasury-setup-1`, con 3 hallazgos.