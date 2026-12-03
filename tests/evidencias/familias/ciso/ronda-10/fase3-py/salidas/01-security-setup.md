# /criterio-security:security-setup seguridad/9400000004-banco-de-paraguay-sintetizado

Soy Alexis. Pongo cada control de la declaración de aplicabilidad al lado de la evidencia de que operó; no acepto riesgos ni declaro cumplido un control.

Alexis quedó listo para Banco de Paraguay (sintetizado), periodo 2026-09, con fecha de corte 2026-10-15. La primera ficha encontró **8 señales**.

**Carpeta y documentos**
- La única carpeta encontrada fue `seguridad/9400000004-banco-de-paraguay-sintetizado`, la del argumento.
- Procesé 31 documentos y todos se pudieron procesar.
- No hay credenciales, llaves ni respaldos en la carpeta, así que no se excluyó nada.
- Tres archivos están fuera de su lugar. No moví ninguno; es solo una sugerencia:
  - Los dos `activos-escaneados_*.csv` de `50-escaneos/` irían en `00-referencia/`.
  - `80-revisiones/INC-2026-41_revision_2026-08-28.pdf` iría en `70-incidentes/`.

**Respuestas tomadas**
- **Entidad:** 9400000004 (identificación sintética), PY, en PYG.
- **Estado:** en `estado-seguridad/9400000004-banco-de-paraguay-sintetizado`.
- **Tablas:** el motor reconoció las columnas de la declaración de aplicabilidad, de sistemas, de terceros y del registro de riesgos sin mapeo, así que `columns` queda vacío.
- **Rostrum:** la configuración no tiene un campo para publicar en Rostrum. No lo inventé, así que eso no quedó registrado.
- **Marca:** no dejé `_CRITERIO_SEGURIDAD.txt` porque nadie dio un sí explícito.

**Términos 1.6**
Mostré el texto tal cual y los aceptó José Francisco Ñáñez el 2026-10-15. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-security-2.1.0-2026-10-15.md` y `.pdf`. La configuración está en `.criterio/seguridad/9400000004/config.json` y se validó sin problemas.

**La primera ficha**
Crucé 2 evidencias de control (A.5.15 y A.8.13), 2 revisiones de accesos (SYS-PAR-01 y 02) y 2 evaluaciones de terceros (PRV-PAR-01 y 02). Las 8 señales son:
- **Controles sin ninguna evidencia de que operaron:** A.5.19, A.5.24 y A.8.8.
- **Revocación decidida y sin ejecutar:** la cuenta USR-202 en SYS-PAR-02 sigue «Activa».
- **Revisión de accesos:** una vencida.
- **Evaluaciones de terceros:** dos vencidas.
- **Aceptación de riesgo:** una vencida.

El reporte del motor trae solo las tres de controles y está completo en `estado-seguridad/9400000004-banco-de-paraguay-sintetizado/corridas/salida-security-setup.md`. Las otras cinco las detallan `/criterio-security:access-reviews`, `/criterio-security:third-parties` y `/criterio-security:risk-register`.

**Cuándo vuelvo:** no creé la tarea diaria porque nadie la autorizó en esta sesión de prueba. A mano se corre con `/criterio-security:security-wake`. La corrida quedó registrada como `2026-10-15-security-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.