# /criterio-assets:assets-wake 

Hoy tocaba `assets-scan`, por la revisión semanal o por documentos nuevos, y no había peticiones abiertas. Los términos ya estaban aceptados desde el 2026-11-25, así que no hubo que registrarlos de nuevo. El inventario no trae documentos nuevos ni cambiados. La ficha del periodo ya tenía las excepciones aprobadas de `30-activos/` y los niveles de servicio de los contratos de `40-proveedores/`, así que no hubo que agregar nada. Las decisiones sobre lo que sigue son del área de tecnología, del comité de arquitectura y de legal.

# Qué cambió en los activos · Banco Bandeirante Sintético · periodo 2026-10

**Entidad:** Banco Bandeirante Sintético (60123456000110) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Domingo, versión 0.3.0 · **Comando:** `assets-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Las licencias en uso de un software superan las compradas (`license_shortfall`) | Ferramenta de analytics: 131 en uso y 120 compradas | 11,00 | — | — | `30-activos/licencas.xlsx` fila 6 |
| 2 | Las licencias en uso de un software superan las compradas (`license_shortfall`) | Design gráfico: 46 en uso y 40 compradas | 6,00 | — | — | `30-activos/licencas.xlsx` fila 5 |
| 3 | Un activo en producción pasó la fecha de fin de soporte de su fabricante sin una excepción aprobada vigente (`asset_out_of_support`) | A-310 · Servidor do banco de dados de clientes: corre en producción y su fabricante terminó el soporte el 2025-12-31; no tiene una excepción aprobada | — | — | 329 | `30-activos/inventario_de_ativos.xlsx` fila 8 |
| 4 | Un activo en producción pasó la fecha de fin de soporte de su fabricante sin una excepción aprobada vigente (`asset_out_of_support`) | A-320 · Sistema operacional do servidor de pagamentos: corre en producción y su fabricante terminó el soporte el 2026-06-30; su excepción venció el 2026-09-30 | — | — | 148 | `30-activos/inventario_de_ativos.xlsx` fila 9 |
| 5 | Un proveedor quedó por debajo de su nivel de servicio y su factura del periodo no trae el crédito que pacta el contrato (`vendor_breach_without_credit`) | Nuvem Paulista · Disponibilidade: dio 99.7 en 2026-10 y el contrato pacta 99.95, con un crédito del 10 %; su factura FP-003 no trae el crédito | 450.000,00 | — | — | `40-proveedores/contrato_nuvem_paulista.pdf` · `40-proveedores/cumprimento_sla_2026-10.xlsx` fila 4 · `40-proveedores/notas_fiscais_fornecedores_2026-10.xlsx` fila 4 |
| 6 | Un proveedor quedó por debajo de su nivel de servicio y su factura del periodo no trae el crédito que pacta el contrato (`vendor_breach_without_credit`) | Enlaces do Atlântico · Disponibilidade: dio 99.2 en 2026-10 y el contrato pacta 99.8, con un crédito del 8 %; su factura FP-004 no trae el crédito | 275.000,00 | — | — | `40-proveedores/contrato_enlaces_do_atlantico.pdf` · `40-proveedores/cumprimento_sla_2026-10.xlsx` fila 5 · `40-proveedores/notas_fiscais_fornecedores_2026-10.xlsx` fila 5 |
| 7 | La factura de la nube de una cuenta supera su presupuesto más la tolerancia de la política (`cloud_over_budget`) | Analytics: la nube facturó 180,000 en 2026-10 y el presupuesto es 150,000; la política tolera un 5 % más | 30.000,00 | — | — | `50-nube/fatura_da_nuvem_2026-10.xlsx` fila 5 · `50-nube/orcamento_da_nuvem_2026.xlsx` fila 4 |
| 8 | La factura de la nube de una cuenta supera su presupuesto más la tolerancia de la política (`cloud_over_budget`) | Canais digitais: la nube facturó 255,000 en 2026-10 y el presupuesto es 225,000; la política tolera un 5 % más | 30.000,00 | — | — | `50-nube/fatura_da_nuvem_2026-10.xlsx` fila 6 · `50-nube/orcamento_da_nuvem_2026.xlsx` fila 5 |
| 9 | Las licencias pagadas sin uso de un software superan el umbral de la política (`license_unused`) | Videoconferência: 190 de 600 licencias pagadas sin uso, el 31.7 %; la política tolera un 15 % | 190,00 | — | — | `30-activos/licencas.xlsx` fila 7 |
| 10 | Las licencias pagadas sin uso de un software superan el umbral de la política (`license_unused`) | Assinatura eletrônica: 80 de 200 licencias pagadas sin uso, el 40 %; la política tolera un 15 % | 80,00 | — | — | `30-activos/licencas.xlsx` fila 8 |
| 11 | Un activo del inventario no tiene dueño (`asset_without_owner`) | A-210 · Servidor de integração: el inventario no le asigna un dueño | — | — | — | `30-activos/inventario_de_ativos.xlsx` fila 6 |
| 12 | Un activo del inventario no tiene dueño (`asset_without_owner`) | A-220 · Balanceador de carga: el inventario no le asigna un dueño | — | — | — | `30-activos/inventario_de_ativos.xlsx` fila 7 |

## El resultado

**Activos en el inventario:** 8 · **Software con licencias:** 7 · **Proveedores con nivel en la ficha:** 4 · **Cuentas de la nube:** 4 · **Excepciones en la ficha:** 2.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-activos/inventario_de_ativos.xlsx`
- `30-activos/licencas.xlsx`
- `40-proveedores/contrato_enlaces_do_atlantico.pdf`
- `40-proveedores/contrato_nuvem_paulista.pdf`
- `40-proveedores/cumprimento_sla_2026-10.xlsx`
- `40-proveedores/notas_fiscais_fornecedores_2026-10.xlsx`
- `50-nube/fatura_da_nuvem_2026-10.xlsx`
- `50-nube/orcamento_da_nuvem_2026.xlsx`
- Fuentes técnicas: F-02 (families/criterio-cto/FUENTES.es.md)

---

Las dos corridas quedaron registradas con el caso 2026-10: `2026-11-25-assets-scan-2` y `2026-11-25-assets-wake-1`.