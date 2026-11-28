# /criterio-data-governance:governance-setup datos/1790765432001-cooperativa-de-ahorro-tungurahua-sintetica

Soy Custodia. Pongo cada dato del catálogo al lado de quien responde por él, de su clasificación y de su plazo; no asigno dueños ni borro nada.

Custodia quedó lista para la cooperativa: hay configuración, términos aceptados, marca en la carpeta y primera ficha de 2026-11. El reporte del catálogo encontró 2 conjuntos sin dueño y 2 sin clasificación.

**Carpeta:** encontré una sola candidata y la tomé: `datos/1790765432001-cooperativa-de-ahorro-tungurahua-sintetica`. Tiene 00-referencia/, 10-catalogo/, 20-informes/ y 30-calidad/, con 11 documentos, todos en su lugar.

**Respuestas sugeridas por los documentos (sesión de prueba):**
- **Entidad:** Cooperativa de Ahorro Tungurahua Sintética, RUC 1790765432001, Ecuador, en USD.
- **Periodo:** 2026-11.
- **Publicación en Rostrum:** sí, porque la política de datos no dice otra cosa.
- **Estado:** `estado-datos/1790765432001-cooperativa-de-ahorro-tungurahua-sintetica`.
- **Tolerancia:** 0.5 %, según la política de datos.
- **Marca `_CRITERIO_DATOS.txt`:** sí.

**Términos (versión 1.6):**
> Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

- **Aceptación:** José Francisco Ñáñez, el 2026-11-25.
- **Comprobante:** `.criterio/terminos/aceptacion-criterio-data-governance-1.2.0-2026-11-25.md`, y el mismo nombre en `.pdf`.
- **Configuración:** `.criterio/gobierno/1790765432001/config.json`.

**Primera ficha (2026-11):** procesé 00-referencia/ y 20-informes/. A la ficha pasaron:
- 2 políticas con su fecha de revisión;
- 4 plazos de conservación;
- 9 términos del informe de junta de 2026-10.

El motor encontró además señales de conservación, de políticas, de registro de bases personales y de glosario. Se ven con `/criterio-data-governance:retention-check` y `/criterio-data-governance:glossary-check`.

El reporte falló al primer intento porque escribí las preguntas de la ficha en un formato que el motor no acepta. Las corregí y volví a calcular.

---

# Cada conjunto con su dueño · Cooperativa de Ahorro Tungurahua Sintética · periodo 2026-11

**Entidad:** Cooperativa de Ahorro Tungurahua Sintética (1790765432001) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Custodia, versión 1.2.0 · **Comando:** `catalog-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-02 · Movimientos: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo_datos.xlsx` fila 3 |
| 2 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-12 · Pagos a proveedores: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo_datos.xlsx` fila 7 |
| 3 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-03 · Proveedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo_datos.xlsx` fila 4 |
| 4 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-22 · Contratos con proveedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo_datos.xlsx` fila 8 |

## El resultado

| Conjunto | Dueño | Clasificación | Tipo | Datos personales |
|---|---|---|---|---|
| DS-01 · Clientes | Gerencia comercial | Confidencial | Clientes | sí |
| DS-02 · Movimientos | — | Restringida | Transaccional | no |
| DS-03 · Proveedores | Compras | — | Proveedores | sí |
| DS-04 · Candidatos | Gestión humana | Confidencial | Candidatos | sí |
| DS-05 · Indicadores de gestión | Planeación | Interna | Transaccional | no |
| DS-12 · Pagos a proveedores | — | Interna | Transaccional | no |
| DS-22 · Contratos con proveedores | Compras | — | Proveedores | no |
| DS-32 · Beneficiarios | Gerencia comercial | Confidencial | Clientes | sí |
| DS-42 · Candidatos a prácticas | Gestión humana | Interna | Candidatos | no |

El dueño y la clasificación los asigna el área: aquí se dice cuál falta.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Entidad, identificación fiscal y país? → Cooperativa de Ahorro Tungurahua Sintética, 1790765432001, Ecuador (sugerida por los documentos; sesión de prueba, 2026-11-25)
- ¿Periodo? → 2026-11 (sugerido por la fecha de la prueba)
- ¿Se publica en Rostrum? → Sí (la política de datos no dice otra cosa)
- ¿Dónde se guarda lo que encuentro? → estado-datos/1790765432001-cooperativa-de-ahorro-tungurahua-sintetica
- ¿Dejo la marca _CRITERIO_DATOS.txt en la carpeta? → Sí (respuesta sugerida)
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-11-25

## Fuentes

- `10-catalogo/catalogo_datos.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

---

**El reloj:** no programé la revisión diaria. Una tarea programada necesita un sí explícito y en esta sesión de prueba nadie lo dio. Para correrla a mano: `/criterio-data-governance:governance-wake`.

**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-11-25-governance-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.