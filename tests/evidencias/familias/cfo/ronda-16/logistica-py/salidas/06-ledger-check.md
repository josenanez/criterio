# /criterio-finance:ledger-check 

El cuadre de septiembre 2026 de Transportes del Chaco (sintéticos) da diferencia 0,00 entre débitos y créditos. Los términos ya estaban vigentes (v1.6, aceptados con la versión 1.8.0), así que no hubo que registrar la aceptación. El motor ya la tenía a nombre de José Francisco Ñáñez, 2026-10-06.

# Cuadre del balance y el mayor · Transportes del Chaco (sintéticos) · periodo 2026-09

**Entidad:** Transportes del Chaco (sintéticos) (88845274-8) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `ledger-check`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

Débitos 2.342.820.000,00 · créditos 2.342.820.000,00 · diferencia 0,00.

| Cuenta | Nombre | Saldo final | Naturaleza |
|---|---|---|---|
| 11100501 | Bancos · cuenta 1 | -28.320.000,00 | débito |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la carpeta de documentos de la entidad? → finanzas/88845274-8-transportes-del-chaco-sinteticos (la única candidata: tiene 00-referencia/ y 9 periodos)
- ¿Cuál es la entidad: nombre, identificación fiscal, país y moneda? → Transportes del Chaco (sintéticos), RUC 88845274-8, Paraguay, PYG (del nombre de la carpeta y del RUC emisor de las facturas emitidas)
- ¿Qué marco contable aplica la entidad? → Normas nacionales del Consejo de Contadores Públicos del Paraguay, para una entidad que no es financiera ni cotiza (FUENTES F-42)
- ¿Cuál es el periodo que se está cerrando? → 2026-09 (el último con 10-contabilidad/)
- ¿Qué cuentas cruzan las facturas? → Ventas 4135 (9 facturas), compras 5135 (3), 5145 (2) y 5195 (2), IVA generado 2408 (9) e IVA descontable 2408 (7), según el mayor
- ¿Qué cuentas se concilian contra auxiliar y qué cuentas bancarias se esperan cada mes? → 1305 clientes y 2205 proveedores (con auxiliar en 2026-08 y 2026-09); bancos andino-16301 y pacifico-16302
- ¿Qué checklist del cierre se usa? → El de la organización: 00-referencia/checklist-cierre.xlsx
- ¿Quién aprueba el cierre y qué festivos tiene el calendario? → Sofía León (Contraloría, tarea C-09 del checklist); festivos: no sé, ninguno en los documentos
- ¿Dónde guardo el estado? → estado-finanzas/88845274-8-transportes-del-chaco-sinteticos
- ¿Acepta los términos de esta versión? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Dejo el archivo _CRITERIO_FINANZAS.txt en la carpeta? → Sí

## Fuentes

- Sin documentos citados.

La corrida quedó registrada con el id `2026-10-06-ledger-check-1`. La salida está en `estado-finanzas/88845274-8-transportes-del-chaco-sinteticos/corridas/salida-ledger-check.md`.