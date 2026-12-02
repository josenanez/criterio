# /criterio-finance:account-reconcile 

Términos vigentes (versión 1.6, aceptados por José Francisco Ñáñez el 2026-10-06). Periodo 2026-09, corte 2026-09-30.

# Conciliación de cuentas · Generadora Eólica de Guanacaste (sintética) · periodo 2026-09

**Entidad:** Generadora Eólica de Guanacaste (sintética) (3101778341) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `account-reconcile`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

| Cuenta | Nombre | Saldo según mayor | Saldo según auxiliar | Diferencia | 0–30 | 31–60 | 61–90 | Más de 90 |
|---|---|---|---|---|---|---|---|---|
| 1305 | Clientes | 19.197.010,00 | 19.197.010,00 | 0,00 | 16.272.010,00 | 2.925.000,00 | 0,00 | 0,00 |
| 2205 | Proveedores | -20.516.958,00 | -20.516.958,00 | 0,00 | -20.516.958,00 | 0,00 | 0,00 | 0,00 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Es esta la carpeta de la entidad? → Sí: finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica (única candidata)
- ¿Nombre, identificación fiscal, país y moneda de la entidad? → Generadora Eólica de Guanacaste (sintética), cédula jurídica 3101778341, Costa Rica, CRC
- ¿Qué marco contable aplica? → NIIF para las PYMES o NIIF completas (F-36); ningún documento dice cuál: a confirmar
- ¿Cuál es el periodo que se está cerrando? → 2026-09
- ¿Qué cuentas cruzan las facturas? → Ventas 4135; compras 5135, 5145, 5195; IVA generado 2408; IVA descontable 2408
- ¿Qué cuentas se concilian contra auxiliar y qué bancos se esperan? → 1305 y 2205; andino-16701 y pacifico-16702
- ¿Qué checklist se usa? → El de la organización: 00-referencia/checklist-cierre.csv
- ¿Quién aprueba el cierre y qué festivos hay? → Sofía León (Contraloría, tarea C-09); festivos: no se tienen a mano
- ¿Dónde se guarda el estado? → estado-finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Se marca la carpeta con _CRITERIO_FINANZAS.txt? → Sí

## Fuentes

- Sin documentos citados.

La corrida quedó registrada como `2026-10-06-account-reconcile-1`. No tuve que registrar la aceptación de términos: el motor ya la traía vigente.