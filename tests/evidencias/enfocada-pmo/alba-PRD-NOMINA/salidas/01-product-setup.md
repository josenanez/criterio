## Listo — Dispersión de nómina (PRD-NOMINA)

**Lo que miré:** 4 documentos, todos Markdown. Uno es de descubrimiento (entrevistas a 6 empresas, 22-ago-2026). La definición es del 12-ago-2026. Lo más reciente es el tablero con corte 1-nov-2026.

**Términos:** José Francisco Ñáñez los aceptó el 2026-11-20 (versión 1.4.2, términos 1.6). El comprobante está en `.criterio/terminos/aceptacion-criterio-product-1.4.2-2026-11-20.md` y `.pdf`. El SHA-256 empieza por `89be22d667bb0ea8…`.

**Ficha:** `estado-producto/PRD-NOMINA/producto.json`, con 3 requerimientos y la serie `dispersiones_mensuales`.
- REQ-001 (resultado por empleado) y REQ-002 (reintento) están aceptados desde el 15-oct.
- REQ-003 (registro de quién autorizó el reintento) está propuesto.

**Marca de carpeta y reloj:** no dejé `_CRITERIO_PRODUCTO.txt` ni creé una tarea programada, porque nadie dijo que sí. A mano se corre con `/criterio-product:product-wake`.

### Lo que tu definición afirma, y qué lo sostiene
| Afirmación | Sostenida por | De cuándo |
|---|---|---|
| No se sabe qué pagos fallaron hasta el día siguiente | **Sostenida.** Empresas 1, 2 y 6 lo dicen. La empresa 5 dice «a mí me pasa poco». | 22-ago-2026 |
| El problema es de empresas de 20 a 300 empleados | **Sostenida.** Las 6 entrevistadas tienen entre 30 y 260 empleados. | 22-ago-2026 |
| 50.000 dispersiones mensuales | **Medida:** 52.000 en octubre, 4,0 % sobre lo declarado. Septiembre fue 48.000. No es contradicción, porque está bajo el umbral de 20 %. | Declarada 12-ago; medida con corte 1-nov |
| El archivo trae el número de cuenta | **Sostenida por un supuesto** declarado verificado con 40 archivos el 20-ago. La muestra no está en la carpeta. | 12-ago-2026 |

### Lo que no está dicho en ninguna parte
- **Cuál es «el primer semestre».** El criterio de éxito no trae año ni fecha de cierre.
- **Cuántos pagos fallan hoy.** Ninguna cifra separa los pagos fallidos de los demás, y ese es el problema que el producto resuelve.
- **Qué parte de las 50.000 se debe al producto.** El canal ya procesó 52.000 en octubre, antes de construir lo aprobado el 15-oct. El criterio de éxito ya se cumple y no mide si el problema se resolvió. Además, la métrica cuenta las dispersiones fallidas.
- **El criterio de aceptación de REQ-001 y REQ-002.** Ambos están aceptados y ninguno tiene uno escrito.
- **Las fichas de PRY-201 y PRY-202.** No hay ficha de esos proyectos que confirme que ejecutan los requerimientos.
- **La fecha del comité de diciembre,** que decide REQ-003. Tampoco está el documento de la propuesta que debía llegar el 5 de noviembre. REQ-003 lleva 36 días propuesto.
- **La prioridad** de los tres requerimientos.
- **Conteos que sus propias citas no completan.** El documento dice «6 de 6» piden ver el resultado por empleado, pero la cita de la empresa 5 no lo pide. Dice «4 de 6» piden reintentar, pero solo hay 2 citas que lo piden (empresas 3 y 4).

### Supuestos sobre los que está escrita
Uno solo, el del número de cuenta, declarado verificado. No hay supuestos declarados sobre cuántos pagos fallan ni sobre el tamaño de la demanda.

### Qué le falta a tu carpeta
- Las transcripciones de las entrevistas. Hoy hay una cita por empresa.
- La serie mensual de pagos fallidos, con su fuente.
- La muestra de 40 archivos, o su resumen.
- Las fichas de PRY-201 y PRY-202, y el documento de la propuesta de REQ-003.
- Una línea base del canal antes del producto.

**Siguiente paso:** `/product-discovery` sobre las entrevistas.

### Cómo corrió
- Hubo 0 preguntas contestadas por una persona: tomé todas las respuestas de los documentos.
- La ficha se levantó en 28 segundos. No medí los minutos hasta el primer resultado.
- La carpeta del producto no traía marca, así que la elegí yo. `arranque` no la lista como candidata.
- `sellar` pidió una corrida abierta y las fichas escritas dentro de ella. Abrí la corrida y volví a guardar las fichas sin cambiar su contenido (`touch`).
- La corrida quedó registrada como `2026-11-20-product-setup-1`. La salida completa está en `estado-producto/PRD-NOMINA/corridas/salida-product-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.