# /criterio-treasury:treasury-setup finanzas/30715660438-constructora-del-parana-sintetica

Soy Áurea. Pongo la caja, los pagos y la deuda al lado de su política, y te digo dónde no cuadran. No muevo dinero.

**Carpeta:** solo encontré una, `finanzas/30715660438-constructora-del-parana-sintetica`. Tiene `00-referencia/`, 9 periodos (de 2026-01 a 2026-09) y un presupuesto (presupuesto-2026), así que trabajé sobre ella.

**Respuestas tomadas de los documentos (sesión de prueba):**
- **Entidad y periodo:** Constructora del Paraná (sintética), 30715660438, Argentina, moneda funcional ARS, periodo 2026-09, aprueba Sofía León. Son los mismos datos de la configuración de Clara.
- **Política de tesorería:** está en `00-referencia/politica-tesoreria.csv`, con el mínimo de caja de cada cuenta y los aprobadores según el monto. No fija un límite de exposición en otras monedas.
- **Cuentas en otra moneda:** ninguna. Los dos extractos traen la columna de moneda y dicen ARS.
- **Umbrales:** usé los de `config.example.json`: desviación contra la proyección 10 %, vencimientos a 30 días y margen del covenant 10 %. Son configuración, no norma.
- **Dónde se guarda el estado:** `estado-finanzas/30715660438-constructora-del-parana-sintetica`, el mismo de Clara y Tomás.
- **Términos (1.6):** «Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal». Los aceptó José Francisco Ñáñez el 2026-10-06.
- **Marca de la carpeta:** no la dejé, porque nadie dijo que sí.

## Listo — Constructora del Paraná (sintética) · tesorería 2026-09

**Lo que miré:** 2 cuentas con extracto · programa de pagos sí · política sí · registro de deuda sí
**Términos:** aceptados para la versión 1.8.0 (términos 1.6) · comprobante en `.criterio/terminos/aceptacion-criterio-treasury-1.8.0-2026-10-06.md` y `.pdf`

El cálculo del periodo encontró además un pago sin los aprobadores que pide la política y un covenant en riesgo. Se ven en detalle con `/criterio-treasury:payment-check` y `/criterio-treasury:debt-watch`.

# La posición de caja · Constructora del Paraná (sintética) · periodo 2026-09

**Entidad:** Constructora del Paraná (sintética) (30715660438) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `cash-position`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El saldo real de una cuenta se aparta de su proyección más del umbral (`cash_vs_forecast`) | pacifico-15702: saldo 75.000.000,00 contra 97.500.000,00 proyectado (-23,1) | 22.500.000,00 | — | — | `2026-09/20-bancos/pacifico-15702/extracto.xlsx` fila 3 · `2026-09/60-tesoreria/flujo-proyectado.xlsx` fila 3 |

## El resultado

**Caja consolidada:** 92.578.750,00

| Cuenta | Moneda | Saldo | Según | Mínimo | Proyectado | Desviación % |
|---|---|---|---|---|---|---|
| andino-15701 | ARS | 17.578.750,00 | extracto | 6.289.375,00 | 17.578.750,00 | 0,00 |
| pacifico-15702 | ARS | 75.000.000,00 | extracto | 35.000.000,00 | 97.500.000,00 | -23,08 |

Áurea no mueve dinero ni entra a un portal bancario: procesa las exportaciones.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `2026-09/20-bancos/pacifico-15702/extracto.xlsx`
- `2026-09/60-tesoreria/flujo-proyectado.xlsx`

**Cuándo vuelvo:** cuando haya pagos programados en los próximos días, cuando una obligación entre en su ventana de vencimiento y una vez por semana. No hay tarea programada, porque pide un sí explícito y en esta sesión no lo hubo. Se corre a mano con `/criterio-treasury:treasury-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.

---
La configuración quedó en `.criterio/tesoreria/30715660438/config.json` y la corrida quedó registrada como `2026-10-06-treasury-setup-1`.