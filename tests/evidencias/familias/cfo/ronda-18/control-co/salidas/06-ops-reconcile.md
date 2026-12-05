# /criterio-finance:ops-reconcile 

En `2026-09/70-operaciones/` no hay carpeta `interfaces/`, así que no había interfaces del core que cruzar este periodo. Solo existe `adquirentes/redpagos`, que corresponde a `/criterio-finance:acquirer-check`. El reporte cubre solo la cuenta puente 2905.

# Conciliación operativa · Distribuidora Control · periodo 2026-09

**Entidad:** Distribuidora Control (900000001) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.9.0 · **Aprueba:** Contralor

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

**Cuentas puente y por aplicar**

| Cuenta | Responsable | Partidas | Saldo | Más viejas que el plazo | 0–30 | 31–60 | 61–90 | Más de 90 |
|---|---|---|---|---|---|---|---|---|
| 2905 | Marta Ríos | 3 | 575.000,00 | 0 | 575.000,00 | 0,00 | 0,00 | 0,00 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- Marco contable de la entidad → Grupo 1 NIIF (F-05). Propuesta tomada de la configuración de ejemplo y del país, sin confirmar con una persona.
- Cuentas que cruzan las facturas → Las que salen de los datos: ventas 4135, compras 5135, 5145 y 5195, IVA generado y descontable 2408.
- Cuentas que se concilian contra auxiliar → 1305 y 2205, con auxiliar en agosto y septiembre.
- Cuentas puente → 2905-por-aplicar, responsable Marta Ríos (`responsables-cuentas.csv`).
- Checklist del cierre → El de la organización (`00-referencia/checklist-cierre.xlsx`), sin aprobar por una persona.
- Quién aprueba el cierre → Contralor, propuesta por omisión y sin confirmar.

## Fuentes

- Sin documentos citados.

Los términos ya estaban vigentes: la aceptación de José Francisco Ñáñez del 2026-10-06 está registrada en la configuración, así que no hizo falta registrarla de nuevo.

La corrida quedó registrada como `2026-10-06-ops-reconcile-1`, con 0 hallazgos. La salida completa está en `estado-finanzas/900000001-distribuidora-control/corridas/salida-ops-reconcile.md`.