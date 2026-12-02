# /criterio-finance:ledger-check 

Los términos están vigentes (versión 1.6, aceptada por José Francisco Ñáñez el 2026-10-06). Corrí el cuadre del periodo 2026-09, el último con contabilidad en la carpeta. Lo tomé de la respuesta sugerida que ya figuraba en el reporte.

# Cuadre del balance y el mayor · Gas Natural del Cusco (sintética) · periodo 2026-09

**Entidad:** Gas Natural del Cusco (sintética) (20770000018) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `ledger-check`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

Débitos 1,219,522.00 · créditos 1,219,522.00 · diferencia 0.00.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la carpeta de la entidad? → La única candidata: finanzas/20770000018-gas-natural-del-cusco-sintetica
- ¿Cuál es la entidad? → Gas Natural del Cusco (sintética), RUC 20770000018, Perú, PEN
- ¿Cuál es el marco contable? → NIIF, versión 2024 oficializada por el Consejo Normativo de Contabilidad (Res. 002-2024-EF/30, F-15); ningún documento de la carpeta lo dice, se tomó la respuesta sugerida
- ¿Cuál es el periodo que se está cerrando? → 2026-09, el último con 10-contabilidad/
- ¿Qué cuentas cruzan las facturas? → Ventas 4135; compras 5135, 5145, 5195; IGV generado y descontable 2408, las que sostienen las facturas del periodo
- ¿Qué cuentas se concilian y qué cuentas bancarias se esperan? → 1305 y 2205, con auxiliar en 2026-08 y 2026-09; bancos andino-17901 y pacifico-17902
- ¿Qué checklist se usa? → El de la organización, 00-referencia/checklist-cierre.csv
- ¿Quién aprueba el cierre y qué festivos hay? → Sofía León (Contraloría, tarea C-09 del checklist); festivos: no sé
- ¿Dónde se guarda el estado? → estado-finanzas/20770000018
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, versión de términos 1.6, 2026-10-06
- ¿Se deja la marca _CRITERIO_FINANZAS.txt? → Sí

## Fuentes

- Sin documentos citados.

La corrida quedó registrada como `2026-10-06-ledger-check-1`. La salida completa está en `estado-finanzas/20770000018/corridas/salida-ledger-check.md`.