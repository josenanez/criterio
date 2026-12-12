# /criterio-finance:account-reconcile 

Las dos cuentas configuradas (1305 y 2205) cruzan con su auxiliar sin diferencia en el periodo 2026-09. No usé la aceptación de términos que dabas en el argumento, porque los términos ya estaban vigentes.

# Conciliación de cuentas · Banco Andino · periodo 2026-09

**Entidad:** Banco Andino (900123456) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 2.2.0 · **Aprueba:** Contralor · **Comando:** `account-reconcile`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

| Cuenta | Nombre | Saldo según mayor | Saldo según auxiliar | Diferencia | 0–30 | 31–60 | 61–90 | Más de 90 |
|---|---|---|---|---|---|---|---|---|
| 1305 | Clientes | 34.453.500,00 | 34.453.500,00 | 0,00 | 29.453.500,00 | 5.000.000,00 | 0,00 | 0,00 |
| 2205 | Proveedores | -23.086.000,00 | -23.086.000,00 | 0,00 | -23.086.000,00 | 0,00 | 0,00 | 0,00 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la carpeta de documentos? → finanzas/900123456-banco-andino (única candidata)
- ¿Entidad, país, moneda y marco contable? → Banco Andino, 900123456, CO, COP, grupo 1 (propuesta por defecto)
- ¿Cuál es el periodo que se está cerrando? → 2026-09 (último con 10-contabilidad)
- ¿Con qué cuentas se cruzan las facturas? → ventas 4135; compras 5135, 5145, 5195; IVA 2408 (las que salen de los datos)
- ¿Cuentas conciliadas contra auxiliar, bancos y transitorias? → 1305, 2205; bancos andino-1101 y pacifico-1102; transitoria 2905
- ¿Checklist? → checklist-cierre.xlsx de la organización, sin aprobar hasta que una persona lo apruebe
- ¿Quién aprueba el cierre y qué festivos? → Contralor; festivo 2026-10-12
- ¿Dónde se guarda el estado? → estado-finanzas/900123456-banco-andino
- ¿Se acepta la versión 1.6 de los términos? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Se deja la marca _CRITERIO_FINANZAS.txt? → Sí (respuesta sugerida)

## Fuentes

- Sin documentos citados.

La corrida quedó registrada como `2026-10-06-account-reconcile-1`. El texto mostrado está en `estado-finanzas/900123456-banco-andino/corridas/salida-account-reconcile.md`.