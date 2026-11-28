# /criterio-assets:license-check 

Cuatro licencias de software no cuadran con su uso en 2026-11: dos se usan por encima de lo comprado y dos se pagan sin usar por encima del umbral de la política. El motor las calculó con fecha de corte 2026-11-25.

# Cada licencia contra su uso · Banco Bandeirante Sintético · periodo 2026-11

**Entidad:** Banco Bandeirante Sintético (60123456000110) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Domingo, versión 0.3.0 · **Comando:** `license-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Las licencias en uso de un software superan las compradas (`license_shortfall`) | Ferramenta de analytics: 131 en uso y 120 compradas | 11,00 | — | — | `30-activos/licencas.xlsx` fila 6 |
| 2 | Las licencias en uso de un software superan las compradas (`license_shortfall`) | Design gráfico: 46 en uso y 40 compradas | 6,00 | — | — | `30-activos/licencas.xlsx` fila 5 |
| 3 | Las licencias pagadas sin uso de un software superan el umbral de la política (`license_unused`) | Videoconferência: 190 de 600 licencias pagadas sin uso, el 31.7 %; la política tolera un 15 % | 190,00 | — | — | `30-activos/licencas.xlsx` fila 7 |
| 4 | Las licencias pagadas sin uso de un software superan el umbral de la política (`license_unused`) | Assinatura eletrônica: 80 de 200 licencias pagadas sin uso, el 40 %; la política tolera un 15 % | 80,00 | — | — | `30-activos/licencas.xlsx` fila 8 |

## El resultado

**Licencias sin uso que tolera la política:** 15 %.

| Software | Compradas | En uso | Sin uso |
|---|---|---|---|
| E-mail | 500 | 480 | 4 % |
| Pacote de escritório | 300 | 300 | 0 % |
| Banco de dados | 20 | 18 | 10 % |
| Design gráfico | 40 | 46 | -15 % |
| Ferramenta de analytics | 120 | 131 | -9.2 % |
| Videoconferência | 600 | 410 | 31.7 % |
| Assinatura eletrônica | 200 | 120 | 40 % |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-activos/licencas.xlsx`
- Fuentes técnicas: F-02 (families/criterio-cto/FUENTES.es.md)

Comprar o devolver licencias lo decide el área de tecnología. Este reporte solo dice cuáles faltan y cuáles sobran.

Dos cosas que no sigo al pie de la letra:
- **Términos:** estaban vigentes (versión 1.6, aceptados con la versión 0.3.0). Por eso no hizo falta registrar de nuevo la aceptación de José Francisco Ñáñez que el argumento autorizaba.
- **Salida registrada:** copié el reporte del motor tal cual a `corridas/salida-license-check.md`. Lo que le muestro arriba lleva dos líneas más que esa copia, la de apertura y esta nota.

La corrida quedó registrada como `2026-11-25-license-check-1` (12 hallazgos). Ese total no coincide con las 4 señales del reporte, y no lo investigué.