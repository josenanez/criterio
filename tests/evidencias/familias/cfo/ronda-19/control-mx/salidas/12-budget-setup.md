# /criterio-budget:budget-setup finanzas/CCM120615R59-comercial-control-centro

Soy Tomás. Dejé la instalación de Comercial Control Centro (CCM120615R59), presupuesto 2026, lista, con la primera ejecución al corte de 2026-09.

**Lo que miré:** 2 versiones del presupuesto, contabilidad de 9 periodos (2026-01 a 2026-09) y 3 actas.

**Versión vigente:** la 2, que es la más reciente de `10-aprobado/`. El acta 01 (2026-01-20) aprueba la versión 1. El acta 05 (2026-06-28) aprueba trasladar 36,000.00 de Publicidad a Eventos.

**Términos:** José Francisco Ñáñez los aceptó para esta prueba, versión 1.6, con fecha 2026-10-06. El comprobante quedó en `.criterio/terminos/` en Markdown y PDF.

**Resultado:** no hay señales abiertas. Todas las líneas están entre 0.00 % y -3.00 % de desviación, y la Nómina está en 0.00 %. Por ejemplo, Publicidad tiene un aprobado al corte de 414,000.00, ejecutado de 401,580.00, comprometido de 12,600.00 y disponible de 125,820.00. El reporte completo es `estado-finanzas/CCM120615R59-comercial-control-centro/presupuesto/2026/reporte-variance-report.md`.

**Preguntas:** nadie respondió en esta prueba, así que tomé las respuestas de los documentos:
- **Umbrales:** los de `config.example.json` (desviación 10 %, comprometido 95 %, proyección vencida 45 días).
- **Fichas PMO:** `estado-pmo/records`, que existe.
- **Fecha del comité:** no aparece en ningún documento y queda vacía.
- **País, moneda y marco:** puse México, MXN y NIF a partir del RFC; hay que confirmarlos.

**Pendientes:**
- **Marca de carpeta:** no dejé `_CRITERIO_FINANZAS.txt`. Es lo único que se escribe dentro de los documentos y nadie lo autorizó.
- **Reloj:** no creé la tarea programada. Se corre a mano con `/criterio-budget:budget-wake`.

**Ficha:** también registré el compromiso abierto del acta 06 (Administración revisa el contrato de vigilancia) y el correo del 2026-10-01 donde Administración dice que va dentro del presupuesto.

La salida quedó en `estado-finanzas/CCM120615R59-comercial-control-centro/corridas/salida-budget-setup.md` y la corrida está registrada.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.