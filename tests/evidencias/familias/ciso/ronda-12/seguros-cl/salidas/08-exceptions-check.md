# /criterio-security:exceptions-check 

Revisé las excepciones de Seguros del Sur (sintéticos) con fecha de corte 2026-10-15. Dos de las cuatro tienen un hueco.

**Lo que hay que atender**
- **EX-02 (A.8.13):** no registra quién la aprobó. Su responsable es Operaciones de TI. Está en `10-controles/excepciones.xlsx`, fila 3.
- **EX-04 (A.5.15):** no tiene responsable. La aprobó el Gerente de tecnología. Está en la fila 5 del mismo archivo.

**El estado de las cuatro excepciones**
| Excepción | Control | Vence | Estado |
|---|---|---|---|
| EX-01 | A.8.5 | 2026-12-31 | vigente |
| EX-02 | A.8.13 | 2027-01-31 | vigente |
| EX-03 | A.8.8 | 2026-07-31 | cerrada |
| EX-04 | A.5.15 | 2027-03-31 | vigente |

El reporte no marca ninguna excepción vencida a esa fecha. No decido si EX-02 o EX-04 se renuevan ni si su control compensatorio basta; eso lo decide una persona.

**Lo que no se procesó:** tres archivos excluidos por omisión porque son credenciales, llaves o respaldos. Son `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`. No los abrí.

Los términos ya estaban vigentes, así que no registré ninguna aceptación. No hubo preguntas en esta corrida.

La corrida quedó registrada como `2026-10-15-exceptions-check-1`. Guardé el reporte en `estado-seguridad/965123456-seguros-del-sur-sinteticos/corridas/salida-exceptions-check.md`.