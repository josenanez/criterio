# /criterio-assets:cloud-check 

Corrí el periodo 2026-11 y salió vacío. La carpeta `50-nube/` solo trae la factura y el presupuesto de 2026-10. Por eso lo que sigue es el periodo 2026-10, el último con factura.

# La nube contra su presupuesto · Transportes y Bodegas del Magdalena Sintéticos · periodo 2026-10

**Entidad:** Transportes y Bodegas del Magdalena Sintéticos (901444777) · **Fecha de corte:** 2026-11-25 · **Agente:** Domingo, versión 0.7.0 · **Comando:** `cloud-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | La factura supera el presupuesto más la tolerancia (`cloud_over_budget`) | Analítica: facturó 36,000,000 contra un presupuesto de 30,000,000; la política tolera un 5 % más | 6.000.000,00 | `50-nube/factura_de_la_nube_2026-10.xlsx` fila 5 · `50-nube/presupuesto_de_la_nube_2026.xlsx` fila 4 |
| 2 | La factura supera el presupuesto más la tolerancia (`cloud_over_budget`) | Canales digitales: facturó 51,000,000 contra un presupuesto de 45,000,000; la política tolera un 5 % más | 6.000.000,00 | `50-nube/factura_de_la_nube_2026-10.xlsx` fila 6 · `50-nube/presupuesto_de_la_nube_2026.xlsx` fila 5 |

## El resultado

**Tolerancia de la política sobre el presupuesto de cada cuenta:** 5 %.

| Cuenta | Facturado | Presupuesto |
|---|---|---|
| Analítica | 36,000,000 | 30,000,000 |
| Canales digitales | 51,000,000 | 45,000,000 |
| Desarrollo | 9,000,000 | 10,000,000 |
| Producción | 82,000,000 | 80,000,000 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-nube/factura_de_la_nube_2026-10.xlsx`
- `50-nube/presupuesto_de_la_nube_2026.xlsx`
- Fuentes técnicas: F-02 (families/criterio-cto/FUENTES.es.md)

---

- **Términos:** vigentes (versión 1.6). No hizo falta registrar la aceptación porque ya constaba. Los hechos con la configuración y el motor de esa corrida: `--today 2026-11-25` en cada llamada que lo aceptó.
- **Periodo:** el comando no traía periodo y elegí 2026-10, el único con factura de la nube. El reporte de 2026-11 quedó escrito, pero vacío.
- **Corrida:** registrada como `2026-11-25-cloud-check-1`, con la salida en `corridas/salida-cloud-check.md`. Esa salida lleva la nota inicial sobre 2026-11 más el reporte de 2026-10, tal como está arriba.
- **Qué decide cada área:** si se amplía el presupuesto de Analítica o de Canales digitales lo decide el área de tecnología con finanzas; aquí solo se dice qué cuentas se pasaron.