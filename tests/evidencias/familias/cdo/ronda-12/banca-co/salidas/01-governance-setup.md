# /criterio-data-governance:governance-setup datos/901555777-banco-cordillera-sintetico

Custodia quedó instalada sobre Banco Cordillera Sintético (NIT 901555777). El primer cruce encontró 21 señales abiertas.

**Instalación**
- Carpeta: `datos/901555777-banco-cordillera-sintetico` (era la única candidata, con 15 documentos).
- Configuración: `.criterio/gobierno/901555777/config.json`.
- Términos 1.6: registrados a nombre de José Francisco Ñáñez el 2026-11-25. Los comprobantes en Markdown y PDF están en `.criterio/terminos/`.
- Respuestas sacadas de los documentos: país CO, moneda COP, tolerancia 0.5 % y publicación en Rostrum activada. El periodo es 2026-11, como indicaste.
- No dejé la marca `_CRITERIO_DATOS.txt`, porque nadie la autorizó.
- No hay tarea programada. Se corre a mano con `/criterio-data-governance:governance-wake`.

**Ficha 2026-11**
- Llevé 3 políticas con su fecha de revisión, 4 plazos de conservación y los 13 términos del informe de junta de octubre.
- Ningún documento dice cada cuántos meses se revisa el registro de cada conjunto en el catálogo ni el de las operaciones de tratamiento. Quedó vacío, y la persona lo tiene que responder.

**Las 21 señales**

| Señal | Cantidad |
|---|---|
| Términos del informe que no están en el glosario | 4 |
| Políticas con la revisión vencida | 3 |
| Conjuntos sin dueño | 3 |
| Conjuntos sin clasificación | 3 |
| Plazos de conservación excedidos | 3 |
| Bases con datos personales sin registrar | 3 |
| Usos de IA sin dueño | 1 |
| Usos de IA con datos personales y sin base legal | 1 |

El reporte `catalog-check` cubre solo dueño y clasificación (6 señales). DS-02, DS-12 y DS-13 no tienen dueño, y DS-03, DS-22 y DS-23 no tienen clasificación. Las otras 15 señales las calculó el motor, pero todavía no hay reporte de ellas.

**Un error en el camino**
El primer reporte falló porque la ficha exige las preguntas como pares pregunta y respuesta. Dejé `questions` vacío y ese pendiente solo aparece aquí.

**Archivos** (en `estado-datos/901555777-banco-cordillera-sintetico/`)
- `gobierno/2026-11/reporte-catalog-check.md`
- `gobierno/2026-11/ficha.json`
- `corridas/salida-governance-setup.md`

La corrida quedó registrada como `2026-11-25-governance-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.