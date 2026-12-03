# /criterio-talent:talent-wake 

Hoy tocaban dos cosas para Consultores Asociados del Café Sintéticos (901777654): la revisión semanal de la carpeta (`talent-scan`) y el estado de las vacantes (`vacancy-status`). Los términos están vigentes y nadie dejó peticiones en Rostrum.

**La carpeta:** no llegó ningún documento nuevo ni cambiado, así que no hubo hojas de vida que llevar a la ficha. La ficha no tiene problemas pendientes. Las fotos de CAN-A02 y CAN-A06 no se abrieron y quedan fuera del análisis. El periodo 2026-11 queda con 15 señales:

| Señal | Candidato o vacante |
|---|---|
| Datos guardados más tiempo del que permite la política (vencieron el 2026-10-07, van 40 días) | CAN-A09 |
| No hay autorización de tratamiento de datos | CAN-A04 |
| La autorización es posterior a la recepción de los datos | CAN-A07 |
| Vacante abierta después de su plazo de cobertura | VAC-A1, VAC-A4 |
| Certificación exigida por el perfil y vencida antes de la postulación | CAN-A10 |
| Título o certificación sin el documento que lo soporte | CAN-A02, CAN-A11 |
| Fecha de retiro distinta entre la hoja de vida y el certificado laboral (2022-08 contra 2021-12) | CAN-A03 |
| Llegaron datos que no se deben tratar; se excluyen del análisis | CAN-A02 (fotografía), CAN-A06 (fotografía y fecha de nacimiento) |
| Requisito esencial del perfil sin evidencia | CAN-A01 (R1), CAN-A08 (R1 y R2) |

**Las vacantes:**

| Vacante | Perfil | Abierta desde | Plazo de la política | Venció | Días después del plazo | Responsable |
|---|---|---|---|---|---|---|
| VAC-A1 | PV-01 | 2026-08-01 | 45 días | 2026-09-15 | 62 | Daniela Cárdenas |
| VAC-A4 | PV-07 | 2026-07-01 | 90 días | 2026-09-29 | 48 | Felipe Arango |

VAC-A2 sigue dentro de su plazo (vence el 2026-12-09). VAC-A3 se cerró el 2026-03-10, antes de su tope.

Quedaron registradas las corridas `talent-scan`, `vacancy-status` y `talent-wake`, todas con el caso 2026-11. Al registrar `vacancy-status`, el motor le contó 15 hallazgos aunque su reporte solo trae 2. Parece que cuenta todas las señales del periodo y no solo las de ese comando.

En la carpeta de corridas había además un registro `2026-12-03-vacancy-status-1.md` que no viene de esta sesión: alguna corrida anterior no recibió `--today` y quedó con la fecha real.

Los reportes completos y lo que se mostró están en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/corridas/`:
- `salida-talent-wake.md`
- `salida-talent-scan.md`
- `salida-vacancy-status.md`