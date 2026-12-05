## Listo — Pagos QR (PRD-QR)

**Lo que miré:** 8 documentos. Tres son de descubrimiento: las entrevistas de septiembre de 2026, las notas de visita de mayo de 2026 y un ticket de junio de 2025. La definición es el caso de negocio del 2026-03-04. Lo más reciente es el acta del comité del 2026-10-08. Todo se pudo procesar.

**Preguntas:** ninguna llegó a una persona, porque la sesión no tiene interfaz. Tomé las respuestas sugeridas por los documentos:
- Gerente: Marcela Ruiz.
- Decide: el Comité de producto.
- Estado: `estado-producto/PRD-QR`.
- Marca de carpeta: puesta, en `_CRITERIO_PRODUCTO.txt`.

**Términos:** José Francisco Ñáñez los aceptó el 2026-11-20 para la versión 1.4.2 (términos 1.6). El comprobante está en `.criterio/terminos/aceptacion-criterio-product-1.4.2-2026-11-20.md` y `.pdf`. Su SHA-256 empieza por 89be22d667bb0ea8…

En corto, los términos dicen:
- El análisis va contrastado contra la evidencia, con la cita del documento de cada cifra.
- No sustituye el juicio de quien decide ni la asesoría profesional.
- Lo ejecuta un modelo de lenguaje, que puede equivocarse.
- Los documentos se procesan en la infraestructura de la plataforma de IA.
- La garantía y la responsabilidad son las de la licencia Apache 2.0.

La nota legal está en https://www.josenanez.com/es/agents/criterio-pmo/legal.

**Registro levantado:** la ficha del producto, 4 requerimientos (3 aceptados y 1 propuesto) y 2 series de métricas, todo con su cita. La corrida quedó como `2026-11-20-product-setup-1`, con 16 hallazgos.

### Lo que tu definición afirma, y qué lo sostiene
| Afirmación | Sostenida por | De cuándo |
|---|---|---|
| El comercio no sabe si el pago entró y llama | Entrevistas: 6 de 8 comercios lo dan como su problema principal | 2026-09-01 |
| El switch responde en menos de 2 s | Prueba de carga con el proveedor (supuesto verificado) | 2026-02-18 |
| 1.200 comercios activos al cierre del año 1 | Tablero: 1.150 en septiembre, 4,2 % de diferencia (imprecisión, no contradicción) | 2026-09-01 |
| 250.000 transacciones mensuales al cierre del año 1 | Tablero: 180.000 en septiembre, **28,0 % por debajo de lo declarado** (caso del 2026-03-04 contra tablero del 2026-09-01) | 2026-09-01 |
| El comercio tiene datos en el punto de venta | Solo un supuesto, sin verificar hace 261 días | 2026-03-04 |

### Lo que no está dicho en ninguna parte
- **Las ~4.000 llamadas al mes:** ningún documento las mide, no hay serie.
- **El comercio objetivo** (facturación bajo 30 millones y sin POS integrado): ninguna entrevista ni nota registra facturación ni POS.
- **Cuándo cierra el «primer año»:** el caso no fija la fecha de inicio, así que la brecha del 28 % no se puede leer contra un plazo.
- **Cobro recurrente (REQ-002):** aprobado el 2026-10-08 sin una cita de quién lo pidió, sin criterio de aceptación y sin proyecto.
- **Conciliación diaria (REQ-003):**
  - No tiene criterio de aceptación.
  - Su única demanda es un ticket de hace 17 meses, sin movimiento.
  - Su doliente es «el área de Operaciones», y un área no es un doliente.
- **Devoluciones parciales (REQ-004):** ningún documento nombra al doliente. La evidencia son notas sin grabación: 3 de 5 comercios lo plantean, y la propuesta lleva 202 días sin decisión.
- **Confirmación del pago (REQ-001):**
  - La intención (2026-09-12) cambió después de la especificación (2026-09-10).
  - No hay plan.
  - No encontré fichas de PRY-101 ni de PRY-105, así que las dos trazas quedan sin confirmar.

### Supuestos sobre los que está escrita
- El caso declara 2. El del switch está verificado. El de **conectividad de datos en el punto de venta** no, y el propio caso admite que no se midió. Pesa mucho, porque la confirmación llega a una app.
- Fuera del caso, las notas de visita asumen que el comercio acepta devolver por el mismo canal en vez de en efectivo. «No lo hemos preguntado directamente», y lleva 202 días sin verificar.
- El problema central sí está sostenido por las entrevistas. Lo que se sostiene solo está en REQ-002 y REQ-003.

### Qué le falta a tu carpeta
- La serie de llamadas mensuales a la línea de atención, con su fuente.
- Transcripciones de las visitas y datos de facturación y POS por comercio.
- Quién pidió el cobro recurrente y con qué criterio se acepta.
- Las fichas de PRY-101 y PRY-105, y un plan para REQ-001.
- La fecha de inicio del año 1.

### Cuándo vuelvo
Sin reloj: nadie dijo que sí a la tarea programada. A mano, con `/criterio-product:product-wake`.

**Después:** `/product-discovery` sobre las entrevistas y las notas, para convertir los temas en requerimientos con la cita de quién los pidió.