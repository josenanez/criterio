# /criterio-finance:account-reconcile 

Las dos cuentas de `accounts.reconcile` cuadran contra su auxiliar en 2026-09. Los términos 1.6 estaban vigentes, así que no hizo falta volver a registrarlos.

# Conciliación de cuentas · Constructora del Paraná (sintética) · periodo 2026-09

**Entidad:** Constructora del Paraná (sintética) (30715660438) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `account-reconcile`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

| Cuenta | Nombre | Saldo según mayor | Saldo según auxiliar | Diferencia | 0–30 | 31–60 | 61–90 | Más de 90 |
|---|---|---|---|---|---|---|---|---|
| 1305 | Clientes | 71.912.500,00 | 71.912.500,00 | 0,00 | 65.037.500,00 | 6.875.000,00 | 0,00 | 0,00 |
| 2205 | Proveedores | -58.685.000,00 | -58.685.000,00 | 0,00 | -58.685.000,00 | 0,00 | 0,00 | 0,00 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la carpeta de la entidad? → finanzas/30715660438-constructora-del-parana-sintetica (única candidata)
- ¿Cuál es la entidad, su identificación, país y moneda? → Constructora del Paraná (sintética), CUIT 30715660438, Argentina, ARS
- ¿Qué marco contable aplica la entidad? → No sé: no consta en los documentos; por confirmar entre NIIF, NIIF para las PYMES o normas de la FACPCE (F-26)
- ¿Cuál es el periodo que se está cerrando? → 2026-09
- ¿Qué cuentas cruzan las facturas? → Ventas 4135; compras 5135, 5145, 5195; IVA generado 2408; IVA descontable 2408 (las que sostienen las facturas del periodo)
- ¿Qué cuentas se concilian contra auxiliar y qué cuentas bancarias se esperan? → 1305 y 2205; andino-15701 y pacifico-15702
- ¿Qué checklist se usa? → El de la organización: 00-referencia/checklist-cierre.xlsx
- ¿Quién aprueba el cierre y qué festivos hay? → Sofía León (C-09); festivos: no los tiene a mano
- ¿Dónde se guarda el estado? → estado-finanzas/30715660438-constructora-del-parana-sintetica
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-06

## Fuentes

- Sin documentos citados.

La corrida quedó registrada como `2026-10-06-account-reconcile-1`. El motor la registró con 6 hallazgos. El reporte no los desglosa, y esa cifra sale tal cual de la salida del motor.