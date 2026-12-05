# /criterio-risk-appetite:appetite-setup riesgos/98765432000110-cooperativa-controle-sintetica

Severo quedó instalado para la Cooperativa Controle Sintética (98765432000110, BR, BRL) y el primer reporte del periodo 2026-10 no tiene nada abierto por atender. Nadie respondió preguntas: tomé las respuestas sugeridas por los documentos.

**Configuración**
- **Carpeta:** la única candidata, `riesgos/98765432000110-cooperativa-controle-sintetica`.
- **Plazos:** 10 días corridos tras el cierre para reportar la exposición, y revisión de la declaración cada 12 meses. Los dos salen de la declaración de apetito.
- **Revisión de cada límite:** la tabla de límites trae su próxima revisión, así que no fijé `limit_review_months`.
- **Rostrum:** publicación activada, por omisión; el marco no dice otra cosa.
- **Marca `_CRITERIO_RIESGOS.txt`:** no la dejé, porque nadie la autorizó.
- **Términos 1.6:** registrados a nombre de José Francisco Ñáñez, con fecha 2026-11-25. Los comprobantes están en `.criterio/terminos/aceptacion-criterio-risk-appetite-1.8.1-2026-11-25.md` y `.pdf`.
- **Configuración:** quedó en `.criterio/apetito/98765432000110/config.json`.

**Ficha 2026-10**
- La declaración de apetito la revisó el conselho el 2026-02-26.
- El acta del comité de la sesión de 2026-11-12 aprueba el exceso de L-04 hasta 2027-01-31, el de L-06 hasta 2027-02-28 y el de L-07 hasta 2027-03-31.
- Las acciones sobre KRI-01 y KRI-06 del acta no van en esta ficha: son del otro agente, Casandra.

**Reporte `limit-check`** (calculado por el motor con `--today 2026-11-25`)
- Cuatro límites están excedidos: L-03, L-04, L-06 y L-07. Ninguno queda sin plan ni aprobación.
- L-03 tiene plan de acción, con vencimiento 2027-01-31.
- L-04, L-06 y L-07 tienen el exceso aprobado por el comité.
- Todas las áreas reportaron dentro del plazo, que vencía el 2026-11-10. L-02 lo hizo el último día.
- Todo lo que llegó se procesó.

**Reloj:** no creé la tarea programada, porque la sesión no tiene interfaz. Se corre a mano con `/criterio-risk-appetite:appetite-wake`.

**Registro:** la corrida quedó registrada como `2026-11-25-appetite-setup-1`, con su salida en `estado-riesgos/98765432000110-cooperativa-controle-sintetica/corridas/salida-appetite-setup.md`. El reporte está en `estado-riesgos/98765432000110-cooperativa-controle-sintetica/apetito/2026-10/reporte-limit-check.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.