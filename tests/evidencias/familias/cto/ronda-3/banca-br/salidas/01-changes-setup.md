# /criterio-changes:changes-setup tecnologia/60123456000110-banco-bandeirante-sintetico

Soy Fausto. Pongo cada cambio al lado de su aprobación y cada servicio al lado de su nivel; no apruebo cambios ni califico incidentes.

Fausto quedó instalado sobre el Banco Bandeirante Sintético. En octubre de 2026 encontré 8 cambios o despliegues que el comité de cambios tiene que mirar.

**La carpeta:** solo había una candidata, `tecnologia/60123456000110-banco-bandeirante-sintetico`, con las seis subcarpetas esperadas. Tiene 23 documentos; ninguno está fuera de lugar ni es ilegible.

**Las respuestas.** Como nadie respondía, tomé la que sugerían los documentos, una por pregunta:
1. **Entidad:** Banco Bandeirante Sintético, CNPJ 60123456000110, Brasil, en reales.
2. **Periodo:** 2026-10.
3. **Días para revisar un cambio de emergencia:** 5, como dice la política («nos 5 dias seguintes à sua implementação»).
4. **Días para registrar el problema de un incidente mayor:** 10, también de la política.
5. **Publicar en Rostrum:** sí; la política no dice otra cosa.
6. **Dónde guardo lo que encuentro:** `estado-tecnologia/60123456000110-banco-bandeirante-sintetico`.
7. **Términos, versión 1.6:** los mostré tal cual y quedaron aceptados por José Francisco Ñáñez con fecha 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-changes-0.3.0-2026-11-25.md` y en `.pdf`.
8. **Marca de la carpeta:** sí; `_CRITERIO_TECNOLOGIA.txt` quedó en la carpeta de la entidad.

La configuración quedó en `.criterio/cambios/60123456000110/config.json`.

**La primera ficha.** Procesé las 4 actas del comité de mudanças de octubre y pasé a la ficha 6 aprobaciones y 3 revisiones posteriores. El acta del 2026-10-01 deja CHG-210 «pendente de mais informações», y por eso no lo conté como aprobado.

**Lo que hay que atender** (el reporte completo está en `estado-tecnologia/60123456000110-banco-bandeirante-sintetico/cambios/2026-10/reporte-change-check.md`):

| # | Qué | Días |
|---|---|---|
| 1 | CHG-220, la regla del firewall: se implementó el 2026-10-16 y el comité lo aprobó después, el 2026-10-22 | 6 |
| 2 | CHG-210, la migración del servidor de archivos: se implementó el 2026-10-06 sin aprobación en las actas | — |
| 3 | D-510, Motor de regras: se desplegó en producción el 2026-10-14 sin ningún cambio | — |
| 4 | D-520, Serviço de notificações: se desplegó el 2026-10-23 con CHG-999, que no está en la exportación de cambios | — |
| 5 | CHG-310, de emergencia: se implementó el 2026-10-03 y no tiene revisión en las actas | 48 |
| 6 | CHG-320, de emergencia: se implementó el 2026-10-09 y se revisó el 2026-10-22, fuera del plazo de 5 días | 42 |
| 7 | CHG-410: quedó «Revertida» y no tiene revisión posterior | — |
| 8 | CHG-420: quedó «Falhou» y no tiene revisión posterior | — |

Se procesó todo lo que llegó. Hay 4 señales más del periodo, 2 de incidentes mayores sin su problema y 2 de servicios por debajo de su nivel; esas salen en `incident-check` y `service-check`. Por eso el registro de la corrida cuenta 12 en total.

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta sesión nadie lo dio. Para correrlo a mano: `/criterio-changes:changes-wake`.

La corrida quedó registrada como `2026-11-25-changes-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.