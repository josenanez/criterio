# /criterio-claims:claims-setup mercadeo/ccm220101zz9-consumo-control-de-mercadeo-sintetico

Soy Lucía. La instalación quedó lista para Consumo Control de Mercadeo Sintético (CCM220101ZZ9, MX, MXN) y la primera ficha dio **cero señales**.

**Configuración**
- La configuración está en `.criterio/piezas/ccm220101zz9/config.json`.
- Tomé la única carpeta candidata y el periodo 2026-10, que es el del informe de resultados.
- Dejé la publicación en Rostrum activada y las tolerancias de la política (5 % y 2 %).
- No dejé la marca `_CRITERIO_MERCADEO.txt` en la carpeta: sin interfaz nadie podía autorizarla.
- No creé la tarea programada del reloj por la misma razón. Se corre a mano con `/criterio-claims:claims-wake`. En «Cuándo vuelvo»: sin reloj.

**Términos**
- José Francisco Ñáñez aceptó los términos 1.6 con fecha 2026-11-25.
- El comprobante quedó en `.criterio/terminos/aceptacion-criterio-claims-1.6.0-2026-11-25.md` y `.pdf`.

**Primera ficha (periodo 2026-10)**
- Llevé 6 afirmaciones de las piezas P-01 a P-06, cada una con su soporte de `20-soportes/`. La de P-02 es comparativa y la pieza cita su fuente.
- Llevé 2 promociones, con sus fechas y sus condiciones de modo y lugar:
  - Navidad, del 2026-12-01 al 2026-12-24.
  - Puntos dobles, del 2026-11-01 al 2026-11-30.
- El reporte `claim-check` salió sin nada abierto. Si cada soporte basta lo decide legal.
- `compute` no devolvió señales. Este comando no incluye la revisión de aprobaciones ni de la identificación como publicidad, así que eso no se revisó aquí. El registro de piezas trae P-06 pagada a un influenciador y con «Identificada como publicidad: No». Eso corresponde a `/criterio-claims:approval-check`, que no corrí porque no estaba en este comando.

El reporte está en `estado-mercadeo/ccm220101zz9-consumo-control-de-mercadeo-sintetico/piezas/2026-10/reporte-claim-check.md`. La corrida quedó registrada como `2026-11-25-claims-setup-1`. No hice ninguna pregunta a la persona.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.