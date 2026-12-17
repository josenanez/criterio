# /criterio-finance:account-reconcile 

Los términos están vigentes (versión 1.6, aceptada en 2.4.2). Tomé el periodo 2026-09, el último que tiene `10-contabilidad/`.

# Conciliación de cuentas · Aseguradora del Pacífico Central (sintética) · periodo 2026-09

**Entidad:** Aseguradora del Pacífico Central (sintética) (3101516239) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 2.4.2 · **Aprueba:** Gerencia financiera · **Comando:** `account-reconcile`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

| Cuenta | Nombre | Saldo según mayor | Saldo según auxiliar | Diferencia | 0–30 | 31–60 | 61–90 | Más de 90 |
|---|---|---|---|---|---|---|---|---|
| 1305 | Clientes | 21.730.510,00 | 21.730.510,00 | 0,00 | 16.780.510,00 | 4.950.000,00 | 0,00 | 0,00 |
| 2205 | Proveedores | -24.114.200,00 | -24.114.200,00 | 0,00 | -24.114.200,00 | 0,00 | 0,00 | 0,00 |
| 2905 |  | — | 1.144.000,00 | — | 1.144.000,00 | 0,00 | 0,00 | 0,00 |

## Lo que no se pudo procesar

- `2026-09/10-contabilidad/auxiliares/2905-por-aplicar.csv`: la cuenta 2905 no está en el balance del periodo, así que no se pudo cruzar contra el mayor.

## Las preguntas que hizo

- ¿Cuál es el periodo que se está cerrando? → 2026-09 (el último con 10-contabilidad/)
- ¿Qué cuentas cruzan las facturas? → Las que salen de los datos: ventas 4135, compras 5135/5145/5195, IVA 2408
- ¿Qué cuentas se concilian contra auxiliar y cuáles son puente? → 1305, 2205 y 2905 (con auxiliar en el periodo); puente: 2905
- ¿El checklist está aprobado? → No: se usa el de la organización y queda sin aprobar hasta que una persona lo apruebe
- ¿Quién aprueba el cierre? → Gerencia financiera (no hay un nombre en los documentos)
- ¿Se deja la marca _CRITERIO_FINANZAS.txt? → No: sesión sin interfaz, no se escribe dentro de los documentos

## Fuentes

- Sin documentos citados.

La corrida quedó registrada como `2026-10-06-account-reconcile-1`. Su salida está en `estado-finanzas/3101516239-aseguradora-del-pacifico-central-sintetica/corridas/salida-account-reconcile.md`.

No registré ninguna aceptación de términos, porque el motor ya los marcaba vigentes y no hizo falta.