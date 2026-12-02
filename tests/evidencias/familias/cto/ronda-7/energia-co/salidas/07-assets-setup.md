# /criterio-assets:assets-setup tecnologia/900555698-comercializadora-de-energia-del-caribe-sintetica

Soy Domingo. Pongo cada activo al lado de su dueño y su soporte, y cada proveedor al lado de su nivel. No elijo proveedores ni interpreto contratos.

**La carpeta.** Encontré una sola:

1. `tecnologia/900555698-comercializadora-de-energia-del-caribe-sintetica`: ya tiene la marca `_CRITERIO_TECNOLOGIA.txt` (Comercializadora de Energía del Caribe Sintética, NIT 900555698) y tiene 00-politica/, 10-cambios/, 20-servicio/, 30-activos/, 40-proveedores/ y 50-nube/.

¿Es esta? → Tomo la respuesta sugerida: sí. Ya estaba marcada, así que no la volví a marcar.

**Lo que procesé:** 23 documentos, todos en su lugar y legibles: 2 en 00-politica, 6 en 10-cambios, 3 en 20-servicio, 4 en 30-activos, 6 en 40-proveedores y 2 en 50-nube. La carpeta sigue la estructura.

**Las preguntas, con la respuesta sugerida desde los documentos y desde el setup de Fausto:**
- **Entidad:** Comercializadora de Energía del Caribe Sintética, NIT 900555698, Colombia, en pesos colombianos (COP).
- **Periodo:** 2026-10, el de las tablas de cumplimiento, facturas y nube.
- **Licencias pagadas sin uso que se toleran (`unused_license_pct`):** 15 %, según la política de cambios y niveles de servicio.
- **Cuánto puede pasarse cada cuenta de la nube de su presupuesto (`cloud_tolerance_pct`):** 5 %, según la misma política.
- **¿Publico en Rostrum lo que encuentro?** Sí; la política no dice otra cosa.
- **¿Dónde guardo lo que encuentro?** En `estado-tecnologia/900555698-comercializadora-de-energia-del-caribe-sintetica`, fuera de los documentos.
- **Términos (versión 1.6, del 2026-11-16):**

  > Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

  → Los acepta José Francisco Ñáñez, el 2026-11-25.

**Listo.** La configuración quedó en `.criterio/activos/900555698/config.json` y pasó la validación sin problemas. El comprobante de la aceptación quedó en `.criterio/terminos/aceptacion-criterio-assets-0.7.0-2026-11-25.md` y en su versión `.pdf`.

**La primera ficha (2026-10).** Procesé las 2 actas del comité de arquitectura y los 4 contratos. A la ficha llevé:
- **2 excepciones:** A-320 hasta el 2026-09-30 (acta de 2026-03) y A-101 hasta el 2027-03-31 (acta de 2026-10).
- **4 niveles de servicio con su crédito:** Centro de Datos Uno, Enlaces del Pacífico, Mesa de Ayuda Sintética y Nube Andina.

El acta solo menciona A-103 («se evaluará su reemplazo»), así que no tiene excepción. El cálculo del periodo dio 12 señales entre los seis chequeos. Este es el de los activos:

---

# Cada activo con su dueño y su soporte · Comercializadora de Energía del Caribe Sintética · periodo 2026-10

**Entidad:** Comercializadora de Energía del Caribe Sintética (900555698) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Domingo, versión 0.7.0 · **Comando:** `asset-check`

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

**El reloj.** ¿Quieres que Domingo revise cada día solo lo que toca? Propongo una tarea programada los días hábiles a las 7:00. → Esa tarea solo se crea con un sí explícito, y en esta sesión nadie lo dio, así que no la creé. A mano se corre con `/criterio-assets:assets-wake`.

**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-11-25-assets-setup-1`, con 12 hallazgos.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.