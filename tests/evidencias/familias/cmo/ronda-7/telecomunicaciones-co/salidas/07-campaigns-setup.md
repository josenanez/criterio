# /criterio-campaigns:campaigns-setup mercadeo/901555218-operador-movil-andino-sintetico

Soy Próspero. Pongo cada campaña al lado de su presupuesto, su factura y su resultado en la plataforma; no apruebo presupuestos ni juzgo campañas.

**Carpeta:** 1. `mercadeo/901555218-operador-movil-andino-sintetico`. Ya tiene la marca `_CRITERIO_MERCADEO.txt` (Operador Móvil Andino Sintético · NIT 901555218) y las carpetas 00-politica/, 10-piezas/, 20-soportes/, 30-promociones/, 40-bases/ y 50-campanas/. Es la única carpeta y ya está marcada, así que la tomo sin volver a marcarla.

Procesé 27 documentos. Todos están en su lugar y ninguno es ilegible.

- **Entidad:** Operador Móvil Andino Sintético · NIT 901555218 · Colombia (COP). Es la misma que ya había fijado el setup de Lucía.
- **Periodo:** 2026-10, el del informe de resultados de `50-campanas/`.
- **Tolerancia sobre el presupuesto:** 5 %, según la política de publicidad de `00-politica/`.
- **Tolerancia entre el resultado y la plataforma:** 2 % al mismo corte, según la misma política.
- **Publicar en Rostrum:** sí, porque la política no dice otra cosa.
- **Estado:** `estado-mercadeo/901555218-operador-movil-andino-sintetico`. Es la misma carpeta que usa Lucía y queda fuera de los documentos.
- **Términos (versión 1.6, 2026-11-16):**

> Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

  José Francisco Ñáñez los aceptó el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-campaigns-1.5.0-2026-11-25.md` y en el `.pdf` del mismo nombre.

**Configuración:** `.criterio/campanas/901555218/config.json`.

**Primera ficha:** del informe de resultados de octubre llevé a la ficha 3 resultados (C-01, C-03 y C-04), con corte al 2026-10-31. El motor encontró 10 señales en el periodo; abajo van las 6 que tienen que ver con el presupuesto. Las otras 4 son 2 facturas de pauta sin campaña ni orden y 2 resultados que no coinciden con la plataforma; se ven con `/criterio-campaigns:invoice-check` y `/criterio-campaigns:result-check`.

# Cada campaña contra su presupuesto · Operador Móvil Andino Sintético · periodo 2026-10

**Entidad:** Operador Móvil Andino Sintético (901555218) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Próspero, versión 1.5.0 · **Comando:** `budget-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La pauta facturada de una campaña supera su presupuesto más la tolerancia de la política (`campaign_over_budget`) | C-01 · Temporada de fin de año: la pauta facturada suma 108,000,000 y el presupuesto es 100,000,000; la política tolera un 5 % más | 8.000.000,00 | — | — | `50-campanas/plan_de_mercadeo.xlsx` fila 2 |
| 2 | La pauta facturada de una campaña supera su presupuesto más la tolerancia de la política (`campaign_over_budget`) | C-32 · Plan familiar: la pauta facturada suma 23,000,000 y el presupuesto es 20,000,000; la política tolera un 5 % más | 3.000.000,00 | — | — | `50-campanas/plan_de_mercadeo.xlsx` fila 8 |
| 3 | Hay pauta facturada después de la fecha de fin de la campaña (`campaign_ran_past_end`) | C-03 · Lanzamiento de la colección: terminaba el 2026-10-15 y hay pauta facturada hasta el 2026-10-31 (F-104) | 25.000.000,00 | — | 16 | `50-campanas/plan_de_mercadeo.xlsx` fila 4 · `50-campanas/facturas_de_pauta.xlsx` fila 5 |
| 4 | Hay pauta facturada después de la fecha de fin de la campaña (`campaign_ran_past_end`) | C-42 · Verano: terminaba el 2026-09-30 y hay pauta facturada hasta el 2026-10-20 (F-42) | 9.000.000,00 | — | 20 | `50-campanas/plan_de_mercadeo.xlsx` fila 9 · `50-campanas/facturas_de_pauta.xlsx` fila 9 |
| 5 | Una campaña no tiene meta ni indicador de medición (`campaign_without_goal`) | C-02 · Clientes recurrentes: el plan no le fija meta ni indicador | — | — | — | `50-campanas/plan_de_mercadeo.xlsx` fila 3 |
| 6 | Una campaña no tiene meta ni indicador de medición (`campaign_without_goal`) | C-22 · Aniversario: el plan no le fija meta ni indicador | — | — | — | `50-campanas/plan_de_mercadeo.xlsx` fila 7 |

## El resultado

**Tolerancia de la política sobre el presupuesto:** 5 %.

| Campaña | Presupuesto | Facturado | Inicio | Fin | Meta | Indicador |
|---|---|---|---|---|---|---|
| C-01 · Temporada de fin de año | 100,000,000 | 108,000,000 | 2026-09-01 | 2026-10-31 | 5000 líneas activadas | Líneas activadas |
| C-02 · Clientes recurrentes | 40,000,000 | 18,000,000 | 2026-09-15 | 2026-11-30 | — | — |
| C-03 · Lanzamiento de la colección | 60,000,000 | 25,000,000 | 2026-09-01 | 2026-10-15 | 3000 portabilidades recibidas | Portabilidades recibidas |
| C-04 · Marca | 30,000,000 | 0 | 2026-08-01 | 2026-12-31 | 2 millones de impresiones | Impresiones |
| C-12 · Reactivación | 15,000,000 | 0 | 2026-10-01 | 2026-11-30 | 800 clientes reactivados | Clientes reactivados |
| C-22 · Aniversario | 25,000,000 | 0 | 2026-10-01 | 2026-11-15 | — | — |
| C-32 · Plan familiar | 20,000,000 | 23,000,000 | 2026-09-01 | 2026-10-31 | 900 líneas activadas | Líneas activadas |
| C-42 · Verano | 18,000,000 | 9,000,000 | 2026-08-01 | 2026-09-30 | 1000 portabilidades recibidas | Portabilidades recibidas |

Si se amplía un presupuesto o se cierra una campaña lo decide el área: aquí se dice cuál se pasó.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-campanas/facturas_de_pauta.xlsx`
- `50-campanas/plan_de_mercadeo.xlsx`
- Fuentes técnicas: F-02 (families/criterio-cmo/FUENTES.es.md)

**Cuándo vuelvo:** sin reloj. En esta sesión de prueba nadie dio un sí explícito a la tarea programada, así que no la creé. Se corre a mano con `/criterio-campaigns:campaigns-wake`.

La corrida quedó registrada como `2026-11-25-campaigns-setup-1`, y lo que se mostró quedó guardado en `estado-mercadeo/901555218-operador-movil-andino-sintetico/corridas/salida-campaigns-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.