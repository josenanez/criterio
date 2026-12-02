# /criterio-security:risk-register 

Los términos 1.6 estaban vigentes. El reporte salió completo y la corrida quedó registrada.

# El registro de riesgos · Petroleira da Bacia de Santos (sintética) · periodo 2026-10

**Fecha de corte:** 2026-10-15 · **Agente:** Alexis, versión 1.8.0

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | Una aceptación de riesgo pasó su fecha de revisión (`risk_acceptance_expired`) | R-03 · Respaldo fuera de sitio a más de 24 horas: aceptado por el Comité de riesgos hasta el 2026-09-30 y no se volvió a revisar | Comité de riesgos | 15 | `40-riesgos/registro-riesgos.xlsx` fila 4 |

## El resultado

| Riesgo | Decisión | Aceptado por | Revisión |
|---|---|---|---|
| R-01 · Sistema heredado sin soporte del fabricante | Aceptar | Gerente general | 2026-12-31 |
| R-02 · Correo sin doble factor para proveedores | Mitigar | — | 2026-12-31 |
| R-03 · Respaldo fuera de sitio a más de 24 horas | Aceptar | Comité de riesgos | 2026-09-30 |
| R-04 · Equipos personales en la red de invitados | Aceptar | Gerente de tecnología | 2026-10-15 |

Ningún riesgo lo acepta el agente: aquí se dice qué aceptación pasó su fecha de revisión. Alguien tiene que volver a decidir R-03.

## Lo que no se pudo procesar

Estos archivos están excluidos por omisión y no se abrieron:
- `00-referencia/credenciales-vpn.txt`
- `10-controles/A.8.24_certificados/servidor-web.pem`
- `90-continuidad/respaldo-correo-2026-06-20.zip`

## Las preguntas que hizo

Todas se contestaron con la respuesta sugerida, porque la sesión no tiene interfaz:
- Carpeta, entidad y periodo: se tomaron del nombre de la carpeta y de la fecha de la prueba.
- Términos 1.6: aceptados por José Francisco Ñáñez, 2026-10-15.
- Programar la revisión diaria (security-wake): No.

## Fuentes

- `40-riesgos/registro-riesgos.xlsx`

Lo que mostré aquí es el reporte tal como lo escribió el motor, con las preguntas resumidas. El texto completo está en `estado-seguridad/45678912000155-petroleira-da-bacia-de-santos-sintetica/corridas/salida-risk-register.md`.

La corrida quedó registrada con el id `2026-10-15-risk-register-1`.