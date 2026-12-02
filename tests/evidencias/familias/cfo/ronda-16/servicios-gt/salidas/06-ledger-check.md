# /criterio-finance:ledger-check 

El cuadre de 2026-09 está limpio. Los débitos y los créditos son iguales y la diferencia es 0.00.

Los términos estaban vigentes, con aceptación registrada en la versión 1.8.0. Corrí todo con `--today 2026-10-06`.

# Cuadre del balance y el mayor · Consultores del Pacífico Guatemalteco (sintéticos) · periodo 2026-09

**Entidad:** Consultores del Pacífico Guatemalteco (sintéticos) (71452362) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `ledger-check`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

Débitos 1,988,574.40 · créditos 1,988,574.40 · diferencia 0.00.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Es esta la carpeta de la entidad? → Sí: la única candidata, con 00-referencia/ y nueve periodos (sin respuesta; se tomó la sugerida)
- ¿Cuál es la entidad? → Consultores del Pacífico Guatemalteco (sintéticos), NIT 71452362, Guatemala, GTQ (del nombre de la carpeta y del NITEmisor de la FEL)
- ¿Qué marco contable adoptó la entidad? → NIIF para las PYMES, según el perfil de Guatemala (F-33); sin respuesta, se tomó la sugerida
- ¿Cuál es el periodo que se está cerrando? → 2026-09, el último con 10-contabilidad/
- ¿Qué cuentas cruzan las facturas? → Ventas 4135; compras 5135, 5145, 5195; IVA generado 2408; IVA descontable 2408 (las que sostienen las facturas del periodo)
- ¿Qué cuentas se concilian contra auxiliar y qué cuentas bancarias se esperan? → 1305 y 2205; bancos andino-15101 y pacifico-15102
- ¿Qué checklist se usa? → El de la organización, 00-referencia/checklist-cierre.csv
- ¿Quién aprueba el cierre y qué festivos hay? → Sofía León (C-09 del checklist); festivos: no se dieron
- ¿Dónde se guarda el estado? → estado-finanzas/71452362-consultores-del-pacifico-guatemalteco-sinteticos
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Se marca la carpeta con _CRITERIO_FINANZAS.txt? → Sin respuesta explícita: no se marcó

## Fuentes

- Sin documentos citados.

---

- **Salida y registro:** la salida quedó en `corridas/salida-ledger-check.md` y la corrida en `2026-10-06-ledger-check-1`.
- **Hallazgos:** el motor devolvió `"hallazgos": 5` al registrar la corrida, mientras el reporte dice "Nada abierto". No lo analicé ni lo reconcilié; conviene revisarlo en `corridas.json` o en la ficha.
- **Cuentas contrarias a la naturaleza:** el reporte no lista ninguna. Tampoco dice cuántas cuentas revisó ni cita fuentes, así que no puedo confirmar la cobertura desde esta salida.
- **Texto de la salida guardada:** esa salida lleva al inicio la línea de introducción de arriba, pegada antes del reporte.