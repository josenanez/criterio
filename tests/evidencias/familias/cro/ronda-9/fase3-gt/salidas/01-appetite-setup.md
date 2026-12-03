# /criterio-risk-appetite:appetite-setup riesgos/9200000002-banco-de-guatemala-sintetizado

Severo quedó listo para el Banco de Guatemala (sintetizado), periodo 2026-09, con fecha de prueba 2026-10-15. Nadie respondía, así que tomé las respuestas del argumento y de los documentos.

**Lo que hay que corregir:** el marco da **8 días hábiles** para reportar la exposición. El motor no tiene forma de contar ese plazo en días hábiles: lo cuenta en días calendario. Por eso puse 8 en la configuración, pero toda señal de reporte tardío hay que revisarla contra el plazo en días hábiles.

**Cómo quedó configurado:**
- **Plazos** (de la declaración y la norma JM-56-2011): la junta revisa la declaración cada 12 meses y cada límite se revisa cada 12 meses.
- **Rostrum:** sí se publica.
- **Estado:** en `estado-riesgos/9200000002-banco-de-guatemala-sintetizado`.
- **Marca `_CRITERIO_RIESGOS.txt`:** no la dejé, porque nadie la autorizó.
- **Términos 1.6:** registré la aceptación de José Francisco Ñáñez con fecha 2026-10-15. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-risk-appetite-1.7.1-2026-10-15.md` y `.pdf`.

**La ficha 2026-09:**
- La declaración, con la revisión de la junta del 2026-02-18.
- Dos excesos de LIM-22 aprobados por el comité, uno en el acta de junio y otro en la de septiembre.
- El acta de septiembre dice que el exceso de LIM-21 «aún no cuenta con aprobación formal», así que no lo registré como aprobado.

**El reporte del motor** (`limit-check`) trae tres señales:
1. **LIM-21** (fraude digital): 1,480,000 GTQ contra un límite de 1,200,000. No tiene plan ni aprobación. Responsable: Gerencia Digital.
2. **LIM-22** (fallas de sistemas): sigue excedido, 920,000 contra 800,000, y su plan PA-22 venció el 2026-10-10 sin cerrarse.
3. **LIM-22**: Operaciones reportó el 2026-10-16. Esa fecha es posterior a la de corte de la prueba (2026-10-15); conviene confirmarla con Operaciones.

`compute` encontró además una cuarta señal: la revisión de un límite está vencida. No sale en este reporte porque le corresponde a `framework-check`.

La salida completa quedó en `estado-riesgos/9200000002-banco-de-guatemala-sintetizado/corridas/salida-appetite-setup.md`, y la corrida quedó registrada como `2026-10-15-appetite-setup-1`.

No creé la tarea diaria porque nadie dio un sí; se corre a mano con `/criterio-risk-appetite:appetite-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.