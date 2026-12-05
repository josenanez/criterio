# /criterio-security:exceptions-check 

Los términos están vigentes (versión 1.6, aceptados por José Francisco Ñáñez el 2026-10-15), así que corrí el reporte. Es el de Comercial Control Sintética (CCM090101AB3), periodo 2026-10, con fecha de corte 2026-10-15.

No hay excepciones vencidas, sin aprobación o sin responsable. Las tres que hay tienen control, responsable, aprobación y vencimiento:

| Excepción | Control | Responsable | Aprobada por | Vence | Estado | Control compensatorio |
|---|---|---|---|---|---|---|
| EX-01 | A.8.5 | Infraestructura | Jefe de seguridad de la información | 2026-12-31 | vigente | Doble factor en la VPN |
| EX-02 | A.8.13 | Operaciones de TI | Gerente de tecnología | 2027-01-31 | vigente | Copia manual semanal |
| EX-03 | A.8.8 | Infraestructura | Jefe de seguridad de la información | 2026-07-31 | cerrada | — |

El motor no abrió tres archivos que excluye por omisión: `00-referencia/credenciales-vpn.txt`, `10-controles/A.8.24_certificados/servidor-web.pem` y `90-continuidad/respaldo-correo-2026-06-20.zip`. Tampoco los abrí yo. Si el control compensatorio basta o si una excepción se renueva es decisión de una persona.

Guardé la salida completa en `estado-seguridad/ccm090101ab3-comercial-control-sintetica/corridas/salida-exceptions-check.md` y registré la corrida como `2026-10-15-exceptions-check-1`, con 0 hallazgos.