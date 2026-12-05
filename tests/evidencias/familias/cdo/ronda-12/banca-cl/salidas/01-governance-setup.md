# /criterio-data-governance:governance-setup datos/97123456-k-banco-austral-sintetico

Custodia quedó instalada sobre Banco Austral Sintético (97123456-k) y la primera corrida dio 15 señales para el periodo 2026-11. El reporte de `catalog-check` muestra 4 de ellas, y las otras 11 son de los demás comandos.

**Qué hice:** tomé las respuestas de los documentos, escribí la configuración, registré la aceptación de los términos 1.6 y llené la ficha de 2026-11. Corrí `compute` y `reporte --what catalog-check`.

**Respuestas que tomé yo, porque nadie las dio:**
- Entidad, país y moneda: Chile, CLP.
- Tolerancia: 0.5 %, la que dice la política de datos.
- Publicar en Rostrum: sí.
- Marca `_CRITERIO_DATOS.txt`: no la dejé, porque nadie la autorizó.
- Reloj: no lo creé, porque necesita un sí explícito. Se corre a mano con `/criterio-data-governance:governance-wake`.

**Términos:** José Francisco Ñáñez los aceptó con fecha 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-data-governance-1.8.0-2026-11-25.md` y `.pdf`.

**La ficha:** registré 2 políticas, 4 plazos de conservación y 9 términos del informe a la junta.

**Lo que muestra el catálogo:**
- DS-02 (Movimientos) y DS-12 (Pagos a proveedores) no tienen dueño de negocio.
- DS-03 (Proveedores) y DS-22 (Contratos con proveedores) no tienen clasificación de confidencialidad.
- Las dos políticas tienen la revisión vencida. La de datos debía revisarse el 2025-06-30 y la de conservación el 2026-03-01.

**Las 15 señales por tipo:**
- 3 términos del informe que no están en el glosario.
- 2 conjuntos sin dueño.
- 2 conjuntos sin clasificación.
- 2 políticas con la revisión vencida.
- 2 conservaciones excedidas.
- 2 bases con datos personales sin registrar.
- 1 uso de IA con datos personales sin base legal.
- 1 uso de IA sin evaluación de impacto.

**Registro de la corrida:** `estado-datos/97123456-k-banco-austral-sintetico/corridas/salida-governance-setup.md`.

El reporte completo de `catalog-check` está en `gobierno/2026-11/reporte-catalog-check.md`, dentro de esa misma carpeta de estado.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.