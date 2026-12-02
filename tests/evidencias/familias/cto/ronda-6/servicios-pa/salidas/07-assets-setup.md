# /criterio-assets:assets-setup tecnologia/155734567-2-2021-servicios-profesionales-del-canal-sinteticos

Soy Domingo. Pongo cada activo al lado de su dueño y su soporte, y cada proveedor al lado de su nivel. No elijo proveedores ni interpreto contratos.

**Carpeta:** solo había una candidata y ya estaba marcada con `_CRITERIO_TECNOLOGIA.txt`, así que la tomé: `tecnologia/155734567-2-2021-servicios-profesionales-del-canal-sinteticos`. Procesé sus 23 documentos; ninguno estaba fuera de lugar ni era ilegible.

**Respuestas que tomé de los documentos y de lo que Fausto ya había fijado:**
- **Entidad:** Servicios Profesionales del Canal Sintético · RUC 155734567-2-2021 · PA · USD
- **Periodo:** 2026-10
- **Licencias pagadas sin uso que se toleran:** 15 %, según la política aprobada el 2025-11-20.
- **Tolerancia sobre el presupuesto de cada cuenta de la nube:** 5 %, según la misma política.
- **Publicar en Rostrum:** sí, porque la política no dice otra cosa.
- **Estado:** `estado-tecnologia/155734567-2-2021-servicios-profesionales-del-canal-sinteticos`

**Términos (versión 1.6):**
> Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

José Francisco Ñáñez los aceptó el 2026-11-25. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-assets-0.7.0-2026-11-25.md` y en el `.pdf` del mismo nombre.

**Configuración:** quedó escrita en `.criterio/activos/155734567-2-2021/config.json`, y el motor la validó sin problemas.

**Ficha de 2026-10:** procesé las dos actas del comité de arquitectura y los cuatro contratos.
- **Excepciones:** dos. A-320 vale hasta el 2026-09-30 (acta de 2026-03) y A-101 hasta el 2027-03-31 (acta de 2026-10).
- **Niveles de servicio:** cuatro, cada uno con su crédito.
- **A-103:** el acta solo dice que «se evaluará su reemplazo», así que no tiene excepción.

El motor encontró 12 señales en el periodo; cuatro son de activos y vienen en este reporte:

---

# Cada activo con su dueño y su soporte · Servicios Profesionales del Canal Sintético · periodo 2026-10

**Entidad:** Servicios Profesionales del Canal Sintético (155734567-2-2021) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Domingo, versión 0.7.0 · **Comando:** `asset-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un activo en producción pasó la fecha de fin de soporte de su fabricante sin una excepción aprobada vigente (`asset_out_of_support`) | A-310 · Servidor de la base de datos de clientes: corre en producción y su fabricante terminó el soporte el 2025-12-31; no tiene una excepción aprobada | — | — | 329 | `30-activos/inventario_de_activos.xlsx` fila 8 |
| 2 | Un activo en producción pasó la fecha de fin de soporte de su fabricante sin una excepción aprobada vigente (`asset_out_of_support`) | A-320 · Sistema operativo del servidor de pagos: corre en producción y su fabricante terminó el soporte el 2026-06-30; su excepción venció el 2026-09-30 | — | — | 148 | `30-activos/inventario_de_activos.xlsx` fila 9 |
| 3 | Un activo del inventario no tiene dueño (`asset_without_owner`) | A-210 · Servidor de integración: el inventario no le asigna un dueño | — | — | — | `30-activos/inventario_de_activos.xlsx` fila 6 |
| 4 | Un activo del inventario no tiene dueño (`asset_without_owner`) | A-220 · Balanceador de carga: el inventario no le asigna un dueño | — | — | — | `30-activos/inventario_de_activos.xlsx` fila 7 |

## El resultado

| Activo | Dueño | Ambiente | Fin de soporte | Excepción hasta |
|---|---|---|---|---|
| A-100 · Sistema central | Infraestructura | Producción | 2028-12-31 | — |
| A-101 · Servidor de reportes | Infraestructura | Producción | 2026-03-31 | 2027-03-31 |
| A-102 · Servidor del laboratorio | Infraestructura | Pruebas | 2024-06-30 | — |
| A-103 · Plataforma de correo | Infraestructura | Producción | 2026-12-31 | — |
| A-210 · Servidor de integración | — | Producción | 2029-06-30 | — |
| A-220 · Balanceador de carga | — | Producción | 2029-06-30 | — |
| A-310 · Servidor de la base de datos de clientes | Infraestructura | Producción | 2025-12-31 | — |
| A-320 · Sistema operativo del servidor de pagos | Infraestructura | Producción | 2026-06-30 | 2026-09-30 |

Si un activo se renueva, se retira o se exceptúa lo decide el comité de arquitectura: aquí se dice cuál corre sin dueño o sin soporte.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-activos/inventario_de_activos.xlsx`
- Fuentes técnicas: F-02 (families/criterio-cto/FUENTES.es.md)

---

Las otras ocho señales salen con sus propios comandos:
- **Licencias:** dos se usan sin licencia y dos se pagan sin uso, en `/criterio-assets:license-check`.
- **Proveedores:** dos incumplieron sin crédito en su factura, en `/criterio-assets:vendor-check`.
- **Nube:** dos cuentas se pasaron de su presupuesto, en `/criterio-assets:cloud-check`.

**Cuándo vuelvo:** sin reloj, porque nadie respondió la pregunta de la tarea programada. Para correrlo a mano: `/criterio-assets:assets-wake`.

La corrida quedó registrada como `2026-11-25-assets-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.