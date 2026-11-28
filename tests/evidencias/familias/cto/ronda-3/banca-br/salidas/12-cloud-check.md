# /criterio-assets:cloud-check 

Dos cuentas de la nube superaron su presupuesto más la tolerancia del 5 % en 2026-10 (periodo de la configuración). Los términos (v1.6) ya estaban vigentes y registrados a nombre de José Francisco Ñáñez, con fecha 2026-11-25. No hubo preguntas.

# La nube contra su presupuesto · Banco Bandeirante Sintético · periodo 2026-10

**Entidad:** Banco Bandeirante Sintético (60123456000110) · **Fecha de corte:** 2026-11-25 · **Agente:** Domingo 0.3.0 · **Comando:** `cloud-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | `cloud_over_budget` | Analytics: facturó 180,000 contra un presupuesto de 150,000; la política tolera un 5 % más | 30.000,00 | `50-nube/fatura_da_nuvem_2026-10.xlsx` fila 5 · `50-nube/orcamento_da_nuvem_2026.xlsx` fila 4 |
| 2 | `cloud_over_budget` | Canais digitais: facturó 255,000 contra un presupuesto de 225,000; la política tolera un 5 % más | 30.000,00 | `50-nube/fatura_da_nuvem_2026-10.xlsx` fila 6 · `50-nube/orcamento_da_nuvem_2026.xlsx` fila 5 |

## El resultado

| Cuenta | Facturado | Presupuesto |
|---|---|---|
| Analytics | 180,000 | 150,000 |
| Canais digitais | 255,000 | 225,000 |
| Desenvolvimento | 45,000 | 50,000 |
| Produção | 410,000 | 400,000 |

**Lo que no se pudo procesar:** todo lo que llegó se procesó. **Preguntas que hizo:** ninguna.

**Fuentes:** `50-nube/fatura_da_nuvem_2026-10.xlsx`, `50-nube/orcamento_da_nuvem_2026.xlsx`, F-02 (families/criterio-cto/FUENTES.es.md).

La corrida quedó registrada como `2026-11-25-cloud-check-1`. La salida está en `estado-tecnologia/60123456000110-banco-bandeirante-sintetico/corridas/salida-cloud-check.md`.

Esta salida es un resumen del reporte del motor, no una copia literal. El archivo guardado es el reporte completo, y la tabla de señales del resumen no incluye las columnas Responsable y Días, que en ambas filas venían vacías. Si se amplía el presupuesto de una cuenta, lo decide el área de tecnología con finanzas.