# /criterio-changes:service-check 

Dos servicios quedaron por debajo del nivel acordado en 2026-10, el periodo de la configuración y de las exportaciones. La decisión sobre ellos es del área de tecnología.

# Cada servicio contra su nivel · Petroleira do Espírito Santo Sintética · periodo 2026-10

**Entidad:** Petroleira do Espírito Santo Sintética (61234567000188) · **Fecha de corte:** 2026-11-25 · **Agente:** Fausto 0.7.0 · **Comando:** `service-check`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Disponibilidad por debajo del nivel acordado (`service_below_level`) | S-11 · Pagamentos on-line: dio 99.4 % y el catálogo acuerda 99.9 % | `20-servicio/disponibilidade_2026-10.xlsx` fila 5 · `00-politica/catalogo_de_servicos.xlsx` fila 5 |
| 2 | Disponibilidad por debajo del nivel acordado (`service_below_level`) | S-12 · Aplicativo móvel: dio 98.7 % y el catálogo acuerda 99.5 % | `20-servicio/disponibilidade_2026-10.xlsx` fila 6 · `00-politica/catalogo_de_servicos.xlsx` fila 6 |

## El resultado

| Servicio | Nivel acordado | Disponibilidad del periodo |
|---|---|---|
| S-01 · Monitoreo de la producción | 99.9 % | 99.95 % |
| S-02 · Pagamentos | 99.5 % | 99.5 % |
| S-03 · E-mail | 99 % | 99.2 % |
| S-11 · Pagamentos on-line | 99.9 % | 99.4 % |
| S-12 · Aplicativo móvel | 99.5 % | 98.7 % |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Fuentes

`00-politica/catalogo_de_servicos.xlsx` · `20-servicio/disponibilidade_2026-10.xlsx`

Notas de la corrida:
- Los términos 1.6 ya estaban aceptados por José Francisco Ñáñez el 2026-11-25. No hubo que registrarlos de nuevo.
- Mi primera llamada usó el periodo 2026-11 y salió con la tabla vacía, porque no hay disponibilidad de noviembre. La repetí con 2026-10. Ese primer intento dejó un `reporte-service-check.md` en `cambios/2026-11/` que no corresponde a esta corrida.
- La corrida quedó registrada como `2026-11-25-service-check-1`. Lo mostrado está en `corridas/salida-service-check.md`.