# /criterio-treasury:treasury-setup finanzas/71452362-consultores-del-pacifico-guatemalteco-sinteticos

Soy Áurea. Pongo la caja, los pagos y la deuda al lado de su política, y te digo dónde no cuadran. No muevo dinero.

Encontré una sola carpeta, la que Clara y Tomás ya marcaron con `_CRITERIO_FINANZAS.txt` (NIT 71452362), y trabajé sobre ella. Como en esta prueba nadie responde, tomé cada respuesta de los documentos y de la configuración de Clara:
- **Entidad y periodo:** periodo 2026-09, moneda funcional GTQ.
- **Política de tesorería:** está en `00-referencia/`.
- **Cuentas en otra moneda:** ninguna. Los dos extractos dicen GTQ.
- **Umbrales:** los de por omisión: desviación 10 %, vencimiento 30 días, margen del covenant 10 %. Son configuración, no norma.
- **Dónde guardo lo que encuentro:** `estado-finanzas/71452362-consultores-del-pacifico-guatemalteco-sinteticos`.
- **Términos:** muestro el resumen tal cual:

  > Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

  José Francisco Ñáñez los aceptó el 2026-10-06 (términos 1.6).

El cálculo de 2026-09 encontró otras dos señales: un firmante sin facultad y un vencimiento cercano. Las muestran `/criterio-treasury:payment-check` y `/criterio-treasury:debt-watch`.

## Listo — Consultores del Pacífico Guatemalteco (sintéticos) · tesorería 2026-09

**Lo que miré:** 2 cuentas con extracto · programa de pagos sí · política sí · registro de deuda sí
**Términos:** aceptados para la versión 1.8.0 · comprobante en `.criterio/terminos/aceptacion-criterio-treasury-1.8.0-2026-10-06.md` y `.pdf`

# La posición de caja · Consultores del Pacífico Guatemalteco (sintéticos) · periodo 2026-09

**Entidad:** Consultores del Pacífico Guatemalteco (sintéticos) (71452362) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `cash-position`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El saldo de una cuenta o de la caja consolidada queda por debajo del mínimo que fija la política (`cash_below_minimum`) | andino-15101: saldo 67,258.80 GTQ, bajo el mínimo de 89,710.56 | 22,451.76 | — | — | `2026-09/20-bancos/andino-15101/extracto.csv` fila 17 · `00-referencia/politica-tesoreria.csv` fila 2 |

## El resultado

**Caja consolidada:** 337,258.80

| Cuenta | Moneda | Saldo | Según | Mínimo | Proyectado | Desviación % |
|---|---|---|---|---|---|---|
| andino-15101 | GTQ | 67,258.80 | extracto | 89,710.56 | 67,258.80 | 0.00 |
| pacifico-15102 | GTQ | 270,000.00 | extracto | 126,000.00 | 270,000.00 | 0.00 |

Áurea no mueve dinero ni entra a un portal bancario: procesa las exportaciones.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/politica-tesoreria.csv`
- `2026-09/20-bancos/andino-15101/extracto.csv`

**Cuándo vuelvo:** cuando haya pagos programados en los próximos días, cuando una obligación entre en su ventana de vencimiento y una vez por semana. **Sin reloj:** la tarea programada necesita un sí explícito y en esta sesión nadie lo dio. Se corre a mano con `/criterio-treasury:treasury-wake`.

La configuración quedó en `.criterio/tesoreria/71452362/config.json` y la corrida quedó registrada como `2026-10-06-treasury-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.