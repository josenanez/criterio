# /criterio-finance:acquirer-check 

Ya terminé: la revisión de adquirentes del periodo 2026-09 corrió y quedó registrada. Esto es lo que mostró el motor:

# Liquidaciones de adquirentes · Distribuidora Control · periodo 2026-09

**Corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara 1.9.0 · **Aprueba:** Contralor

**Lo que hay que atender:** nada abierto en lo que procesa este comando.

| Adquirente | Vendido | Neto liquidado | Comisión | Tarifa pactada | Sin liquidar | Neto distinto | Sobre la tarifa |
|---|---|---|---|---|---|---|---|
| redpagos | 33.085.000,00 | 32.357.130,00 | 595.530,00 | 2,00 % | 0 | 0 | 0 |

**No se pudo procesar:** nada; todo lo que llegó se procesó.

**Preguntas que hizo Clara, todas sin confirmar con una persona:** marco contable (Grupo 1 NIIF), cuentas que cruzan facturas, cuentas a conciliar (1305 y 2205), cuenta puente (2905, responsable Marta Ríos), checklist de la organización sin aprobar y aprobador (Contralor, por omisión).

**Cómo quedó:**
- Los términos (versión 1.6) ya estaban vigentes y aceptados desde la instalación 1.9.0. No hizo falta registrar de nuevo la aceptación a nombre de José Francisco Ñáñez.
- Usé el periodo 2026-09, que es el de la configuración. La carpeta solo tiene un adquirente (redpagos) y su tarifa está en `00-referencia/tarifas-adquirentes.csv`.
- Guardé lo mostrado en `estado-finanzas/900000001-distribuidora-control/corridas/salida-acquirer-check.md`. La corrida quedó como `2026-10-06-acquirer-check-1`, con 0 hallazgos.
- El reporte del motor también está en `estado-finanzas/900000001-distribuidora-control/cierre/2026-09/reporte-acquirer-check.md`.