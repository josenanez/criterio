# /criterio-data-quality:lineage-setup datos/901888789-consultores-del-eje-cafetero-sinteticos

Soy Ariadna. Sigo cada cifra de los informes hasta su fuente, su corte y su linaje; no corrijo cifras.

**La carpeta:** encontré una sola, `datos/901888789-consultores-del-eje-cafetero-sinteticos`. Ya tiene el archivo `_CRITERIO_DATOS.txt` que la identifica (Consultores del Eje Cafetero Sintéticos · NIT 901888789) y las cuatro subcarpetas 00-referencia/, 10-catalogo/, 20-informes/ y 30-calidad/. Trabajo sobre ella. Tiene 11 documentos; ninguno está fuera de lugar y todos se pudieron procesar.

**Respuestas que tomé de lo que ya dejó Custodia y de los documentos:**
- **Entidad:** Consultores del Eje Cafetero Sintéticos, NIT 901888789, Colombia (COP).
- **Periodo:** 2026-11.
- **Tolerancia:** 0.5 %, de `00-referencia/politica_de_datos.pdf`.
- **Publicar en Rostrum:** sí; la política no dice otra cosa.
- **Estado:** `estado-datos/901888789-consultores-del-eje-cafetero-sinteticos`.
- **Archivo de marca:** la carpeta ya lo tenía, así que no lo volví a pedir.

**Términos (versión 1.6):**

> Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

José Francisco Ñáñez los aceptó el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-data-quality-1.5.1-2026-11-25.md` y en el `.pdf` del mismo nombre.

**Configuración:** `.criterio/calidad/901888789/config.json`.

Procesé `20-informes/informe_junta_2026-10.pdf` y llevé sus 9 cifras a la ficha, todas con corte 2026-10-31. Hay que atender 6: 2 no coinciden con su fuente, 2 no tienen fuente y 2 vienen de otro corte.

# Cada cifra contra su fuente · Consultores del Eje Cafetero Sintéticos · periodo 2026-11

**Entidad:** Consultores del Eje Cafetero Sintéticos (901888789) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.5.1 · **Comando:** `figure-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | `figure_differs_from_source` | «Honorarios netos»: el informe trae 9,520,000,000 y la fuente 9,400,000,000 al mismo corte, 2026-10-31: una diferencia de 120,000,000, más allá de la tolerancia del 0.5 % | 120.000.000,00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 6 |
| 2 | `figure_differs_from_source` | «Anticipos»: el informe trae 5,100,000,000 y la fuente 5,000,000,000 al mismo corte, 2026-10-31: una diferencia de 100,000,000, más allá de la tolerancia del 0.5 % | 100.000.000,00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 10 |
| 3 | `figure_without_source` | «Índice de satisfacción»: 8.1 no tiene fuente en el linaje ni en las cifras de la fuente exportadas | 8,10 | `20-informes/informe_junta_2026-10.pdf` |
| 4 | `figure_without_source` | «Índice de rotación de consultores»: 4.2 no tiene fuente en el linaje ni en las cifras de la fuente exportadas | 4,20 | `20-informes/informe_junta_2026-10.pdf` |
| 5 | `cutoff_mismatch` | «Horas facturables»: el informe declara el corte 2026-10-31, y su cifra, 7,600,000,000, es la de la fuente al 2026-09-30 | 7.600.000.000,00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 13 |
| 6 | `cutoff_mismatch` | «Cartera vencida de clientes»: el informe declara el corte 2026-10-31, y su cifra, 1,180,000,000, es la de la fuente al 2026-09-30 | 1.180.000.000,00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 3 |

## El resultado

**Tolerancia de la política de datos:** 0.5 %.

| Indicador | Corte | En el informe | En la fuente | Estado |
|---|---|---|---|---|
| Cartera vencida de clientes | 2026-10-31 | 1,180,000,000 | 1,250,000,000 | otro corte |
| Clientes con proyectos | 2026-10-31 | 84,200 | 84,200 | coincide |
| Honorarios netos | 2026-10-31 | 9,520,000,000 | 9,400,000,000 | distinta |
| Margen de proyectos | 2026-10-31 | 3,400,000,000 | 3,400,000,000 | coincide |
| Anticipos | 2026-10-31 | 5,100,000,000 | 5,000,000,000 | distinta |
| Horas facturables | 2026-10-31 | 7,600,000,000 | 7,800,000,000 | otro corte |
| Costo por propuesta ganada | 2026-10-31 | 185,000 | 185,000 | coincide |
| Índice de satisfacción | 2026-10-31 | 8.1 | — | sin fuente |
| Índice de rotación de consultores | 2026-10-31 | 4.2 | — | sin fuente |

Cuál cifra es la correcta lo decide quien firma el informe: aquí se dice cuál no coincide con su fuente.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-informes/informe_junta_2026-10.pdf`
- `30-calidad/cifras_fuente.xlsx`
- Fuentes técnicas: F-01, F-02 (families/criterio-cdo/FUENTES.es.md)

El reporte completo, con todas sus columnas, está en `estado-datos/901888789-consultores-del-eje-cafetero-sinteticos/calidad/2026-11/reporte-figure-check.md`.

**Tarea programada:** nadie dio un sí explícito, así que no la creé. Para correr la revisión a mano: `/criterio-data-quality:lineage-wake`.

**Cuándo vuelvo:** no queda programada; solo cuando se corra a mano.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.