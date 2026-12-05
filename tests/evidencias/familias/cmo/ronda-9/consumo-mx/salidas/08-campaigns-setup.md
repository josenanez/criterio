# /criterio-campaigns:campaigns-setup mercadeo/cms210415xy3-consumo-maya-sintetico

Próspero quedó instalado sobre Consumo Maya Sintético (cms210415xy3) y la corrida está registrada con 12 señales. No se ofreció el reloj, porque en esta prueba nadie podía contestar. Se corre a mano con `/criterio-campaigns:campaigns-wake`.

**Lo que fijé desde los documentos, sin preguntar:**
- **Carpeta y entidad:** `mercadeo/cms210415xy3-consumo-maya-sintetico` era la única candidata. La entidad es México, MXN, y el periodo es 2026-10.
- **Política:** tolera un 5 % sobre el presupuesto de una campaña y un 2 % de diferencia entre el resultado y la plataforma. La atribución es la última interacción.
- **Rostrum:** sí, porque la política no dice otra cosa.
- **Marca de la raíz:** no la dejé, porque nadie la autorizó.
- **Términos 1.6:** los registré a nombre de José Francisco Ñáñez, con fecha 2026-11-25. Los comprobantes quedaron en `.criterio/terminos/aceptacion-criterio-campaigns-1.7.0-2026-11-25.md` y `.pdf`.
- **Configuración:** `.criterio/campanas/cms210415xy3/config.json`.

**Primera ficha:** el informe de resultados trae tres resultados con corte al 2026-10-31:
- C-01, ventas atribuidas: 4.600.
- C-03, visitas a la tienda: 3.100.
- C-04, impresiones: 1.840.000.

**Lo que muestra el reporte `budget-check`:**
- **Pasaron su presupuesto más la tolerancia:**
  - C-01 facturó 108.000.000 contra 100.000.000, un excedente de 8.000.000.
  - C-32 facturó 23.000.000 contra 20.000.000, un excedente de 3.000.000.
- **Siguieron después de su fin:**
  - C-03 terminaba el 2026-10-15 y hay pauta hasta el 2026-10-31 (F-104), 25.000.000, 16 días.
  - C-42 terminaba el 2026-09-30 y hay pauta hasta el 2026-10-20 (F-42), 9.000.000, 20 días.
- **Sin meta ni indicador en el plan:** C-02 y C-22.

El cálculo trajo además señales que `budget-check` no muestra:
- 2 facturas de pauta sin cuadrar.
- 2 resultados que difieren de la plataforma.
- 1 conversión atribuida dos veces.
- 1 conversión sin campaña.

Esas salen en `invoice-check`, `result-check` y `attribution-check`.

Si se amplía un presupuesto o se cierra una campaña lo decide el área de mercadeo.

El reporte completo está en `estado-mercadeo/cms210415xy3-consumo-maya-sintetico/campanas/2026-10/reporte-budget-check.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.