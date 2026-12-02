# /criterio-assets:license-check 

Los términos vigentes (versión 1.6) ya estaban aceptados, así que no hizo falta registrar nada. No hubo preguntas en esta corrida.

# Cada licencia contra su uso · Petroleira do Espírito Santo Sintética · periodo 2026-11

**Entidad:** Petroleira do Espírito Santo Sintética (61234567000188) · **Fecha de corte:** 2026-11-25 · **Agente:** Domingo 0.7.0 · **Comando:** `license-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | Las licencias en uso superan las compradas (`license_shortfall`) | Ferramenta de analytics: 131 en uso y 120 compradas | 11,00 | `30-activos/licencas.xlsx` fila 6 |
| 2 | Las licencias en uso superan las compradas (`license_shortfall`) | Design gráfico: 46 en uso y 40 compradas | 6,00 | `30-activos/licencas.xlsx` fila 5 |
| 3 | Licencias pagadas sin uso por encima del umbral (`license_unused`) | Videoconferência: 190 de 600 sin uso, el 31.7 %; la política tolera un 15 % | 190,00 | `30-activos/licencas.xlsx` fila 7 |
| 4 | Licencias pagadas sin uso por encima del umbral (`license_unused`) | Assinatura eletrônica: 80 de 200 sin uso, el 40 %; la política tolera un 15 % | 80,00 | `30-activos/licencas.xlsx` fila 8 |

## El resultado

Licencias sin uso que tolera la política: 15 %.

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

## Fuentes

- `30-activos/licencas.xlsx`
- Fuentes técnicas: F-02

Dos software se usan por encima de lo comprado y dos tienen más licencias sin uso que lo que tolera la política. Si se compran o se devuelven licencias lo decide el área de tecnología, no este reporte.

El reporte completo está en `estado-tecnologia/61234567000188-petroleira-do-espirito-santo-sintetica/activos/2026-11/reporte-license-check.md`. La corrida quedó registrada como `2026-11-25-license-check-1`, con la salida guardada en `corridas/salida-license-check.md`.