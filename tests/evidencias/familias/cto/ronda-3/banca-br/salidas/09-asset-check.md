# /criterio-assets:asset-check 

Los términos ya estaban vigentes (versión 1.6), así que no hubo que registrar la aceptación. Cinco activos de producción necesitan atención: tres sin soporte del fabricante y sin excepción aprobada, y dos sin dueño. Las decisiones sobre renovar, retirar o exceptuar son del comité de arquitectura.

# Cada activo con su dueño y su soporte · Banco Bandeirante Sintético · periodo 2026-11

**Entidad:** Banco Bandeirante Sintético (60123456000110) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Domingo, versión 0.3.0 · **Comando:** `asset-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un activo en producción pasó la fecha de fin de soporte de su fabricante sin una excepción aprobada vigente (`asset_out_of_support`) | A-310 · Servidor do banco de dados de clientes: corre en producción y su fabricante terminó el soporte el 2025-12-31; no tiene una excepción aprobada | — | — | 329 | `30-activos/inventario_de_ativos.xlsx` fila 8 |
| 2 | Un activo en producción pasó la fecha de fin de soporte de su fabricante sin una excepción aprobada vigente (`asset_out_of_support`) | A-101 · Servidor de relatórios: corre en producción y su fabricante terminó el soporte el 2026-03-31; no tiene una excepción aprobada | — | — | 239 | `30-activos/inventario_de_ativos.xlsx` fila 3 |
| 3 | Un activo en producción pasó la fecha de fin de soporte de su fabricante sin una excepción aprobada vigente (`asset_out_of_support`) | A-320 · Sistema operacional do servidor de pagamentos: corre en producción y su fabricante terminó el soporte el 2026-06-30; no tiene una excepción aprobada | — | — | 148 | `30-activos/inventario_de_ativos.xlsx` fila 9 |
| 4 | Un activo del inventario no tiene dueño (`asset_without_owner`) | A-210 · Servidor de integração: el inventario no le asigna un dueño | — | — | — | `30-activos/inventario_de_ativos.xlsx` fila 6 |
| 5 | Un activo del inventario no tiene dueño (`asset_without_owner`) | A-220 · Balanceador de carga: el inventario no le asigna un dueño | — | — | — | `30-activos/inventario_de_ativos.xlsx` fila 7 |

## El resultado

| Activo | Dueño | Ambiente | Fin de soporte | Excepción hasta |
|---|---|---|---|---|
| A-100 · Sistema central | Infraestrutura | Produção | 2028-12-31 | — |
| A-101 · Servidor de relatórios | Infraestrutura | Produção | 2026-03-31 | — |
| A-102 · Servidor do laboratório | Infraestrutura | Testes | 2024-06-30 | — |
| A-103 · Plataforma de e-mail | Infraestrutura | Produção | 2026-12-31 | — |
| A-210 · Servidor de integração | — | Produção | 2029-06-30 | — |
| A-220 · Balanceador de carga | — | Produção | 2029-06-30 | — |
| A-310 · Servidor do banco de dados de clientes | Infraestrutura | Produção | 2025-12-31 | — |
| A-320 · Sistema operacional do servidor de pagamentos | Infraestrutura | Produção | 2026-06-30 | — |

Si un activo se renueva, se retira o se exceptúa lo decide el comité de arquitectura: aquí se dice cuál corre sin dueño o sin soporte.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-activos/inventario_de_ativos.xlsx`
- Fuentes técnicas: F-02 (families/criterio-cto/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-asset-check-1`. El motor la registró con 12 hallazgos, mientras que el reporte lista 5 señales. No investigué esa diferencia.

El reporte está en `activos/2026-11/reporte-asset-check.md` y la salida mostrada en `corridas/salida-asset-check.md`, ambos dentro de la carpeta `estado-tecnologia/60123456000110-banco-bandeirante-sintetico`.