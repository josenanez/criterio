# /criterio-data-governance:glossary-check 

Los términos estaban vigentes (versión 1.6), así que no hizo falta registrar la aceptación de José Francisco Ñáñez. El reporte del periodo 2026-11 tiene 5 señales abiertas. La única pregunta del motor fue el periodo, y tomé 2026-11 por la fecha de la prueba.

# El glosario y el registro · Operador Logístico de Colón Sintético · periodo 2026-11

**Entidad:** Operador Logístico de Colón Sintético (155790123-2-2018) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Custodia, versión 1.5.1 · **Comando:** `glossary-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Cita |
|---|---|---|---|---|
| 1 | Conjunto con datos personales que no está en el registro de bases (`personal_data_unregistered`) | DS-03 · Proveedores | Compras | `10-catalogo/catalogo_datos.xlsx` fila 4 · `10-catalogo/registro_de_bases_personales.xlsx` |
| 2 | Conjunto con datos personales que no está en el registro de bases (`personal_data_unregistered`) | DS-32 · Destinatarios | Gerencia comercial de carga | `10-catalogo/catalogo_datos.xlsx` fila 9 · `10-catalogo/registro_de_bases_personales.xlsx` |
| 3 | Término del informe sin definición en el glosario (`term_not_in_glossary`) | «Costo por envío» | — | `20-informes/informe_junta_2026-10.pdf` |
| 4 | Término del informe sin definición en el glosario (`term_not_in_glossary`) | «Índice de rotación del inventario en bodega» | — | `20-informes/informe_junta_2026-10.pdf` |
| 5 | Término del informe sin definición en el glosario (`term_not_in_glossary`) | «Margen operacional» | — | `20-informes/informe_junta_2026-10.pdf` |

## El resultado

Términos del informe de la junta contra el glosario:

| Término | En el glosario |
|---|---|
| Fletes por cobrar vencidos | sí |
| Clientes con envíos | sí |
| Fletes netos | sí |
| Margen operacional | no |
| Recaudo contra entrega | sí |
| Contenedores movilizados | sí |
| Costo por envío | no |
| Índice de satisfacción | sí |
| Índice de rotación del inventario en bodega | no |

Conjuntos con datos personales contra el registro de bases:

| Conjunto | En el registro |
|---|---|
| DS-01 · Clientes | sí |
| DS-03 · Proveedores | no |
| DS-04 · Candidatos | sí |
| DS-32 · Destinatarios | no |

Lo que exige la ley de cada país sobre el registro de bases de datos personales y sobre las bases legales lo confirma el área. Aquí solo se compara el catálogo con el registro de la organización.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Qué periodo se evalúa? → 2026-11
- ¿Moneda de la entidad? → USD (sugerida: Panamá; los documentos no la dicen)

## Fuentes

- `10-catalogo/catalogo_datos.xlsx`
- `10-catalogo/registro_de_bases_personales.xlsx`
- `20-informes/informe_junta_2026-10.pdf`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-glossary-check-1`, con 13 hallazgos. El reporte está en `estado-datos/155790123-2-2018-operador-logistico-de-colon-sintetico/gobierno/2026-11/reporte-glossary-check.md`. Lo mostrado quedó en `corridas/salida-glossary-check.md`, en la misma carpeta de estado.