# /criterio-security:risk-register 

Hay una aceptación de riesgo vencida (R-03). Los demás riesgos están dentro de su fecha de revisión o son de mitigación. La decisión sobre R-03 es de una persona.

# El registro de riesgos · Operador Logístico del Caribe Sintético · periodo 2026-10

**Entidad:** Operador Logístico del Caribe Sintético (901999456) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.0.1 · **Comando:** `risk-register`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una aceptación de riesgo pasó su fecha de revisión (`risk_acceptance_expired`) | R-03 · Respaldo fuera de sitio a más de 24 horas: aceptado por Comité de riesgos hasta el 2026-09-30, y no se volvió a revisar | — | Comité de riesgos | 15 | `40-riesgos/registro-riesgos.csv` fila 4 |

## El resultado

| Riesgo | Decisión | Aceptado por | Revisión |
|---|---|---|---|
| R-01 · Sistema heredado sin soporte del fabricante | Aceptar | Gerente general | 2026-12-31 |
| R-02 · Correo sin doble factor para proveedores | Mitigar | — | 2026-12-31 |
| R-03 · Respaldo fuera de sitio a más de 24 horas | Aceptar | Comité de riesgos | 2026-09-30 |
| R-04 · Equipos personales en la red de invitados | Aceptar | Gerente de tecnología | 2026-10-15 |

Ningún riesgo lo acepta el agente: aquí se dice qué aceptación pasó su fecha de revisión.

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión (por su nombre es una credencial o una llave).
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión (.pem es una llave, una credencial o un respaldo).
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión (.zip es una llave, una credencial o un respaldo).

## Las preguntas que hizo

- ¿Es esta la carpeta de seguridad de la entidad? → Sí: seguridad/901999456-operador-logistico-del-caribe-sintetico (única candidata, respuesta sugerida en sesión de prueba sin interfaz).
- ¿Entidad, identificación fiscal y país? → Operador Logístico del Caribe Sintético, NIT 901999456, Colombia (tomado del nombre de la carpeta; respuesta sugerida).
- ¿Periodo? → 2026-10 (respuesta sugerida a partir de la fecha de la prueba).
- ¿Columnas de la tabla de sistemas, del registro de terceros y del registro de riesgos? → Las reconocidas por su nombre; sin mapeo en columns (respuesta sugerida).
- ¿Dónde se guarda lo que se encuentra? → estado-seguridad/901999456-operador-logistico-del-caribe-sintetico (respuesta sugerida).
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-15.
- ¿Dejo la marca _CRITERIO_SEGURIDAD.txt en la carpeta? → Sí (respuesta sugerida).

## Fuentes

- `40-riesgos/registro-riesgos.csv`

La corrida quedó registrada como `2026-10-15-risk-register-1`.

Dos precisiones sobre cómo la ejecuté:
- Los términos ya estaban vigentes y aceptados (versión 1.6). No tuve que registrar la aceptación otra vez; el reporte la muestra con el nombre indicado.
- Guardé en `salida-risk-register.md` el texto de arriba. La versión corta de "lo que no se pudo procesar" y de las preguntas la reescribí a mano, así que difiere un poco del reporte del motor. El reporte original está intacto en `estado-seguridad/901999456-operador-logistico-del-caribe-sintetico/seguridad/2026-10/reporte-risk-register.md`.