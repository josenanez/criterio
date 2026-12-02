# /criterio-finance:account-reconcile 

Los términos 1.6 están vigentes, aceptados por José Francisco Ñáñez el 2026-10-06. Tomé el periodo 2026-09, el último con contabilidad. El reporte quedó escrito por el motor en `cierre/2026-09/reporte-account-reconcile.md`.

# Conciliación de cuentas · Operadora de Vaca Muerta Sintética · periodo 2026-09

**Entidad:** Operadora de Vaca Muerta Sintética (30717331598) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `account-reconcile`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

| Cuenta | Nombre | Saldo según mayor | Saldo según auxiliar | Diferencia | 0–30 | 31–60 | 61–90 | Más de 90 |
|---|---|---|---|---|---|---|---|---|
| 1305 | Clientes | 98.332.500,00 | 98.332.500,00 | 0,00 | 82.582.500,00 | 15.750.000,00 | 0,00 | 0,00 |
| 2205 | Proveedores | -84.827.050,00 | -84.827.050,00 | 0,00 | -84.827.050,00 | 0,00 | 0,00 | 0,00 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Es esta la carpeta de la entidad? → Sí: finanzas/30717331598-operadora-de-vaca-muerta-sintetica (única candidata)
- Entidad, identificación fiscal, país y moneda → Operadora de Vaca Muerta Sintética · CUIT 30717331598 · Argentina · ARS (de la carpeta y del CUIT y MonId PES de las facturas)
- Marco contable → No sé: ningún documento lo declara; en Argentina la entidad elige entre NIIF, NIIF para las PYMES o normas de la FACPCE (F-26)
- ¿Qué periodo se está cerrando? → 2026-09, el último con 10-contabilidad/
- Cuentas que cruzan las facturas → Ventas 4135; compras 5135, 5145, 5195; IVA generado y descontable 2408 (las que sostienen las facturas del periodo)
- Cuentas que se concilian contra auxiliar y cuentas bancarias → 1305 y 2205; bancos andino-17301 y pacifico-17302
- Checklist → El de la organización: 00-referencia/checklist-cierre.xlsx
- Quién aprueba el cierre y festivos → Sofía León (C-09 del checklist); festivos: ninguno a mano
- Dónde se guarda el estado → estado-finanzas/30717331598-operadora-de-vaca-muerta-sintetica
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Se deja la marca _CRITERIO_FINANZAS.txt? → Sí

## Fuentes

- Sin documentos citados.

La corrida quedó registrada como `2026-10-06-account-reconcile-1`.