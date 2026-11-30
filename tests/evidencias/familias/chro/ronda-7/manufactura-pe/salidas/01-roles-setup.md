# /criterio-roles:roles-setup talento/20608765432-ensambladora-del-callao-sintetica

Dejé Norma lista para la Ensambladora del Callao Sintética (RUC 20608765432), con fecha de prueba 2026-11-16. Ya llevé los cuatro perfiles a la ficha de 2026-11 y el motor sacó el primer reporte.

**Cómo quedó configurada.** Cada respuesta salió de la política de selección y de los perfiles:
- **Estándar:** O*NET 31.0, desde `00-referencia/onet-31-0-sintetico/`. Una destreza o un conocimiento es exigible desde una importancia de 3,5, como dice la política. Probé la descarga con 51-2092.00 y con 51-1011.00, y las dos se procesaron.
- **Revisión de perfiles:** cada 12 meses.
- **Lo que no se pide:** edad, sexo, estado civil, fotografía y apariencia.
- **Estudios frente a la CINE:** Secundaria es CINE 3 y Licenciatura es CINE 6. Con O*NET esa comparación no se calcula, pero la equivalencia quedó escrita.
- **Términos:** quedaron aceptados a nombre de José Francisco Ñáñez. El comprobante está en `.criterio/terminos/aceptacion-criterio-roles-1.2.0-2026-11-16.md` y en su `.pdf`.
- **Marca:** dejé `_CRITERIO_TALENTO.txt` en la carpeta de la entidad.
- **Configuración:** está en `.criterio/perfiles/20608765432/config.json`.

**Lo que encontró el reporte `profile-check`:**

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Perfil sin ocupación | PM-04 · Auxiliar de bodega de planta: el perfil no tiene un código de ocupación que lo ate a un estándar | — | `10-perfiles/PM-04_auxiliar-de-bodega-de-planta.docx` |
| 2 | Revisión vencida | PM-01 · Operario de ensamble: tocaba revisarlo el 2026-01-10 | 310 | `10-perfiles/PM-01_operario-de-ensamble.docx` |
| 3 | Falta algo de su ocupación | PM-01: «Production and Processing», conocimiento de la ocupación 51-2092.00 en O*NET, no está en el perfil, y el perfil no dice por qué no aplica | — | `10-perfiles/PM-01_operario-de-ensamble.docx` |
| 4 | Requisito sin tarea | PM-01: el requisito R3 «Buena presencia» no se apoya en ninguna tarea del perfil | — | `10-perfiles/PM-01_operario-de-ensamble.docx` |

Todo lo que llegó se procesó, y no hice ninguna pregunta en esta corrida. El reporte completo está en `estado-talento/20608765432-ensambladora-del-callao-sintetica/perfiles/2026-11/reporte-profile-check.md`. El motor encontró también otras señales que este reporte no muestra:
- **Requisitos que la ley o la política no permiten pedir:** por ejemplo, PM-04 pide «Hombre entre 25 y 35 años» y PM-03 pide «Profesar la religión católica». Salen con `/criterio-roles:profile-language`.
- **Perfiles que se solapan:** PM-01 y PM-02 tienen la misma ocupación. Sale con `/criterio-roles:profile-map`.

No creé la tarea programada porque necesita un sí explícito y en esta prueba nadie puede darlo. A mano se corre con `/criterio-roles:roles-wake`. Por ahora queda sin reloj.

La corrida quedó registrada como `2026-11-16-roles-setup-1`, y lo que mostré está en `estado-talento/20608765432-ensambladora-del-callao-sintetica/corridas/salida-roles-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.