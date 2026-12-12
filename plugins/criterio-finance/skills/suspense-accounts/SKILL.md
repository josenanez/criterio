---
name: suspense-accounts
description: "Las cuentas puente, transitorias y por aplicar: cada partida con su antigüedad y la cuenta con su responsable. Úsalo al revisar partidas por aplicar, consignaciones sin identificar o traslados que no se cerraron, o al configurar qué cuentas son puente. Suspense accounts, clearing accounts, unapplied items, aging."
---

# Las cuentas puente y por aplicar

Las cuentas son las de `accounts.suspense` en la configuración, por prefijo (como `2905` o `1690`), y sus partidas, el auxiliar de cada una en `<AAAA-MM>/10-contabilidad/auxiliares/`, con el número de la cuenta al inicio del nombre: fecha, documento, descripción y valor.

El responsable de cada cuenta sale de `00-referencia/responsables-cuentas.*` (cuenta, responsable); el prefijo más largo que coincide es el que manda.

| Lo que encuentra | Señal |
|---|---|
| Una partida con más días que `suspense_item_days` (30 por defecto) a la fecha de corte | `suspense_item_aged` |
| Una cuenta con partidas y sin responsable en la referencia | `suspense_without_owner` |
| Una cuenta de la configuración sin auxiliar del periodo | `reconciliation_stale` |

El reporte muestra cada cuenta con su saldo y sus partidas en tramos de 0–30, 31–60, 61–90 y más de 90 días.

## Lo que no se hace

No se aplica una partida a un cliente ni se reclasifica: la cuenta puente se muestra con su responsable y la decide esa persona.
