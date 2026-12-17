[English](DISENO.md) · [← La familia](README.es.md)

# criterio-cfo · el diseño de la familia

**Estado: construida y probada sobre material sintético.** Los 31 comandos, los veinte skills y el motor de cálculo
están construidos; el motor pasa su prueba determinista contra el material de cuatro industrias y
dos entidades de control (`tests/criterio-cfo/`), y los agentes pasaron la ronda completa sobre las seis entidades ([las rondas](../../tests/evidencias/familias/cfo/RONDAS.md)).
Alcance en [ADR 0006](../../docs/decisions/0006-scope-cfo.md); cómo se reparte el trabajo entre el
motor y el agente, en [ADR 0008](../../docs/decisions/0008-cfo-motor-procesa-tablas.md).

**Esta es la hoja de diseño de la familia**: los documentos que procesa, las señales que calcula el código, cada comando con su entrada, su proceso y su reporte, y las decisiones tomadas. Qué hace la familia, cómo se instala, sus fichas y sus invariantes, la estructura de carpetas, Rostrum, la cadencia, las pruebas y la hoja de ruta están en su [página](README.es.md).

Tres agentes que extienden la capacidad del área financiera: preparan el trabajo del cierre,
del presupuesto y de la tesorería, y lo contrastan contra todos los soportes para señalar qué no cuadra, qué no
tiene soporte y qué se reporta distinto de lo que dicen los documentos. El modelo de lenguaje
(LLM) extrae; el código calcula; el estado del cierre y del presupuesto lo declara siempre una
persona.

Primera versión: NIIF adoptadas localmente, en Colombia y Ecuador, con la factura electrónica de
la DIAN y del SRI.

**Cómo trabajan.** Automatizados: procesan los documentos, calculan las señales y preparan cada
entregable sin intervención. Semiautomatizados cuando falta un dato que ningún documento trae
—la entidad, el periodo, el umbral, quién aprueba—: entonces le preguntan a la persona, dicen qué
preguntaron y siguen con la respuesta.

**Fuentes.** Toda fuente que se usa para procesar —anexos técnicos, normas, cifras de terceros—
está en [`FUENTES.es.md`](FUENTES.es.md) con su versión, su enlace, la fecha de consulta y su
estado. El diseño, la documentación y las pruebas citan esas fuentes por su identificador.

**De dónde sale este documento.** Las tablas de agentes, señales, comandos y cifras no se
escriben aquí: salen de tres fuentes, [`familia.json`](familia.json), [`carpetas.json`](carpetas.json)
y [`fuentes.json`](fuentes.json), que `scripts/familias.py` escribe en este diseño, en `FUENTES.es.md`,
en la página de la familia, en los README de `criterio-finance` y `criterio-budget` y, con
`scripts/criterio-familias.mjs`, en el portal. Una puerta de
`scripts/verificar.py` falla si alguna copia no cuadra, si un comando cita una carpeta que no está
en la estructura o si se apoya en una fuente por verificar.

**Lo que más se pregunta**, en [`PREGUNTAS.es.md`](PREGUNTAS.es.md) ([English](PREGUNTAS.md)), y **hacia dónde va**, en la [hoja de ruta](README.es.md#hoja-de-ruta).

## Un agente por rol

<!-- cfo:agentes · generado por scripts/familias.py; no se edita a mano -->
| Rol | Agente | Plugin | Qué hace |
|---|---|---|---|
| Contralor | **Clara** — del latín *clarus*, «claro»: que los libros digan lo mismo que los soportes | `criterio-finance` | El cierre mensual con su checklist y su evidencia, las conciliaciones bancarias y de cuentas, la factura electrónica contra la contabilidad y el paquete para el auditor |
| FP&A | **Tomás** — del arameo *t’oma*, «el gemelo»: pone el presupuesto al lado de su gemelo, la ejecución | `criterio-budget` | El presupuesto aprobado contra lo ejecutado y lo comprometido, la proyección al cierre del año, los traslados y el material del comité de presupuesto |
| Tesorería | **Áurea** — del latín *aureus*, «de oro»: la caja | `criterio-treasury` | La caja contra su mínimo y su proyección, cada pago programado contra quién puede aprobarlo, la exposición cambiaria contra su límite, y la deuda contra su vencimiento y sus covenants |
<!-- /cfo:agentes -->

Como en la familia PMO, cada agente deja su resultado en su ficha, y los demás parten de ella. Las fichas y las invariantes que las gobiernan, en la [página de la familia](README.es.md#los-agentes-y-sus-fichas).

## Los documentos que procesan

| Documento | Formato esperado | Agente |
|---|---|---|
| Balance de comprobación y libro mayor | Exportación del ERP en Excel o CSV | Los dos |
| Auxiliares de bancos y extractos bancarios | Excel, CSV o PDF con texto | Clara |
| Facturas electrónicas emitidas y recibidas, Colombia | XML de la DIAN (UBL 2.1, CUFE), según el anexo técnico vigente | Clara |
| Comprobantes electrónicos, Ecuador | XML del SRI, esquema offline, clave de acceso de 49 dígitos | Clara |
| Checklist de cierre | Excel o Markdown, con responsable y fecha | Clara |
| Requerimientos del auditor y sus respuestas | Word, PDF, correo | Clara |
| Presupuesto aprobado y sus versiones | Excel | Tomás |
| Órdenes de compra y compromisos | Exportación del ERP | Tomás |
| Proyecciones de cada área | Excel | Tomás |
| Actas del comité de presupuesto y de traslados | Word, PDF | Tomás |
| Fichas de proyectos de la familia PMO | `ficha-pm.json` y fichas de Vera | Tomás, solo lectura |

Los formatos de la DIAN (F-01) y del SRI (F-04) se toman de su fuente técnica oficial y se
confirman campo por campo antes de escribir el lector ([ADR 0006](../../docs/decisions/0006-scope-cfo.md), regla 2).
Dónde va cada documento, en la [estructura de carpetas recomendada](README.es.md#la-estructura-de-carpetas-recomendada).

## Las señales: lo que calcula el código

<!-- cfo:senales · generado por scripts/familias.py; no se edita a mano -->
**Clara · Contralor**

| Señal | Se levanta cuando |
|---|---|
| `close_task_overdue` | Una tarea del checklist pasó su fecha y no tiene evidencia |
| `close_task_done_without_evidence` | Una tarea figura cumplida y ningún documento la sostiene |
| `trial_balance_unbalanced` | Los débitos y los créditos del balance de comprobación no suman lo mismo |
| `ledger_vs_trial_balance` | El saldo de una cuenta en el mayor no es el del balance de comprobación |
| `balance_contrary_to_nature` | Una cuenta cierra con un saldo contrario a su naturaleza: un banco o un inventario en crédito, un proveedor en débito |
| `bank_unreconciled` | Hay movimientos del extracto sin su registro, o registros sin su movimiento |
| `reconciling_item_aged` | Una partida conciliatoria lleva más días de los configurados |
| `reconciliation_stale` | La conciliación de una cuenta no se actualizó en el periodo |
| `account_unreconciled` | El saldo de una cuenta en el mayor no es el de su auxiliar (cuentas por cobrar, por pagar, inventarios, activos fijos, intercompañías) |
| `einvoice_not_recorded` | Una factura electrónica emitida o recibida no tiene registro contable |
| `recorded_without_einvoice` | Un registro que la necesita no tiene factura electrónica que lo soporte |
| `einvoice_amount_mismatch` | El valor o el impuesto del XML no es el del registro |
| `einvoice_duplicate` | El mismo CUFE o la misma clave de acceso aparece registrado dos veces |
| `invoice_outside_authorization` | Una factura recibida cae fuera de su autorización: en Honduras, fuera de su rango autorizado o emitida después de su fecha límite, y no sustenta el crédito fiscal del ISV; en Paraguay, emitida antes de la vigencia de su timbrado, y SIFEN la rechaza |
| `audit_request_unanswered` | Un requerimiento del auditor no tiene respuesta con soporte |
| `declared_close_vs_evidence` | El cierre se reporta como cerrado y hay señales abiertas que ese estado no explica |
| `interface_unposted` | Un lote que el core procesó no está contabilizado |
| `interface_double_posted` | Un lote del core está contabilizado más de una vez |
| `interface_difference` | Un lote está contabilizado por un valor distinto del core, o sin lote en el core |
| `suspense_item_aged` | Una partida de una cuenta puente o por aplicar lleva más días de los configurados |
| `suspense_without_owner` | Una cuenta puente tiene partidas y ningún responsable |
| `sale_unsettled` | Una venta con tarjeta o por pasarela no tiene liquidación después del plazo |
| `settlement_short` | El neto liquidado no es el bruto menos comisión, retención y contracargo |
| `fee_over_rate` | La comisión del adquirente pasa la tarifa pactada |

**Tomás · FP&A**

| Señal | Se levanta cuando |
|---|---|
| `variance_over_threshold` | Lo ejecutado al corte se aparta del presupuesto más del porcentaje configurado |
| `committed_near_approved` | Ejecutado más comprometido se acerca a lo aprobado sin holgura |
| `forecast_over_approved` | La proyección al cierre del año supera lo aprobado |
| `forecast_stale` | La proyección del área no se actualizó en los días configurados |
| `transfer_without_approval` | Un traslado o una modificación no tiene el acta que lo aprueba |
| `budget_version_mismatch` | El informe usa una versión del presupuesto distinta de la aprobada |
| `spend_without_budget_line` | Hay gasto en una cuenta o centro de costo sin línea presupuestal |
| `declared_vs_evidence` | El área se reporta dentro del presupuesto y los números no lo sostienen |
| `project_budget_mismatch` | El presupuesto de un proyecto en su ficha no es el que tiene asignado el área |
| `capex_over_approved` | Un proyecto de inversión ejecutó más de lo aprobado, sin acta |
| `capex_without_approval` | Un proyecto de inversión ejecuta sin valor aprobado |

**Áurea · Tesorería**

| Señal | Se levanta cuando |
|---|---|
| `cash_below_minimum` | El saldo de una cuenta o de la caja consolidada queda por debajo del mínimo que fija la política |
| `cash_vs_forecast` | El saldo real de una cuenta se aparta de su proyección más del umbral |
| `fx_exposure_over_limit` | La posición en otra moneda, convertida con la tasa de la política, supera su límite |
| `payment_without_approval` | Un pago programado no tiene las aprobaciones que pide la política para su monto |
| `signatory_without_authority` | Quien aprueba un pago no tiene la facultad según la matriz de firmas, o no está en ella |
| `covenant_at_risk` | Un indicador de un contrato de deuda, calculado desde el balance que cierra Clara, cruza su límite o queda a menos del margen de él |
| `maturity_near` | Una obligación de deuda o una inversión vence dentro de los días configurados |
| `payment_unidentified` | Un pago recibido no está aplicado a ninguna factura u obligación |
| `payment_double_applied` | Un pago está aplicado por más de lo que vale |
| `payment_misapplied` | Un pago de un tercero está aplicado a la cuenta de otro |
| `customer_over_limit` | Un cliente debe más que su cupo aprobado |
| `overdue_without_action` | Una factura vencida pasó los días de mora de la política sin gestión de cobro |
| `promise_broken` | Una promesa de pago venció y lo pagado no la cubre |
| `contact_outside_hours` | Una gestión de cobro se hizo fuera del horario de la política |
| `contact_too_frequent` | Un deudor recibió más gestiones en una semana de las que permite la política |
<!-- /cfo:senales -->

Los umbrales son configuración de cada organización, con un valor por defecto declarado; ninguno
es una norma.

## Las tres clases, como en la familia PMO

**A · Lo que hace, y hoy consume tiempo de alguien:** armar la ficha del cierre, conciliar
extractos contra auxiliares, cruzar cada factura electrónica con su registro, consolidar la
ejecución contra el presupuesto, preparar el informe y el material del comité.

**B · Lo que hace, y hoy no se hace:** cruzar todas las facturas electrónicas del periodo contra la
contabilidad, no una muestra; revisar todas las tareas del cierre contra su evidencia; comparar la
versión del presupuesto que usa cada informe con la aprobada; cruzar el presupuesto de cada
proyecto con el del área.

**C · Lo que no hace:** no registra asientos ni los corrige; no presenta declaraciones ni reportes a
supervisores; no opina sobre deducibilidad, tarifas ni tratamientos NIIF en la primera versión, y
no dice de memoria una tarifa, un plazo ni el valor de una unidad tributaria; no firma; no declara
el estado del cierre ni del presupuesto.

## El checklist del cierre

El checklist llega de una de dos formas, y la persona elige:

1. **Lo carga la organización** en el modelo definido.
2. **Clara recomienda uno por industria** —banca, cooperativas, retail y minería, las cuatro de las
   pruebas— como borrador. Una persona lo revisa y lo aprueba antes de usarlo; hasta entonces el
   estado del cierre se calcula, pero el informe dice que el checklist no está aprobado.

El modelo es una hoja con estas columnas:

| Columna | Qué lleva | Obligatoria |
|---|---|---|
| `id` | Identificador único de la tarea, por ejemplo `C-07` | Sí |
| `tarea` | Qué se hace | Sí |
| `area` | Contabilidad, tesorería, impuestos, nómina… | Sí |
| `responsable` | Una persona, no un área | Sí |
| `dia_limite` | Día hábil del cierre en que vence (D+3) o fecha | Sí |
| `depende_de` | Ids de las tareas que tienen que estar antes | No |
| `evidencia_esperada` | Qué documento la prueba: «conciliación firmada», «acta del comité» | Sí |
| `criticidad` | Alta, media o baja | Sí |

## El formato común de los reportes

Todo reporte de Clara y de Tomás sale en Markdown, y Rostrum lo publica, con la misma estructura y en este
orden, de lo más importante a lo menos:

1. **Encabezado:** entidad, periodo, fecha de corte, versión del agente.
2. **Lo que hay que atender:** las señales abiertas ordenadas por importancia (criticidad, monto y
   antigüedad), cada una con su responsable y su cita.
3. **El resultado:** la tabla propia de cada comando.
4. **Lo que no se pudo procesar:** cada archivo con el motivo y dónde debería estar.
5. **Las preguntas que hizo** y la respuesta que tomó.
6. **Fuentes:** cada documento citado, con su ruta y su fecha, y las fuentes normativas o técnicas
   por su identificador de [`FUENTES.es.md`](FUENTES.es.md).

## Los comandos de Clara, en orden de importancia

`finance-setup` va primero porque los demás lo necesitan: compara la carpeta con la estructura
recomendada, hace las preguntas que ningún documento responde y deja la configuración.

<!-- cfo:comandos-clara · generado por scripts/familias.py; no se edita a mano -->
| # | Comando | Entrada | Proceso (lo calcula el código) | Reporte |
|---|---|---|---|---|
| 0 | `finance-setup` | La carpeta raíz. Preguntas: entidad y NIT, RUC, RUT o RFC, país, grupo NIIF (F-05, F-06, F-15, F-18, F-20), ERP, moneda, periodo, umbrales, quién aprueba, plan de cuentas | Inventario de lo que hay; compara la carpeta con la estructura recomendada; no crea, mueve ni renombra nada | Configuración guardada; inventario por carpeta (qué hay, qué falta, qué está fuera de su lugar y dónde iría); checklist cargado o recomendado; la primera ficha del cierre |
| 1 | `close-scan` | El periodo completo | Extrae el texto de cada documento con su huella; solo reprocesa lo que cambió; actualiza la ficha con la cita de cada dato | Qué cambió en el periodo; qué se agregó a la ficha; las señales nuevas; lo que no se pudo procesar y por qué |
| 2 | `close-status` | `00-referencia/checklist-cierre.xlsx`, `40-soportes/` y la ficha | Cruza cada tarea con su evidencia, su fecha y sus dependencias; calcula el avance con evidencia ponderado por criticidad | Estado declarado contra estado evidenciado; tabla de tareas ordenada por criticidad y vencimiento: cumplida con evidencia, cumplida sin evidencia, vencida, en plazo, bloqueada por otra; la ruta crítica del cierre |
| 3 | `bank-reconcile` | Cada carpeta de `20-bancos/`: extracto y auxiliar, con fecha, descripción, referencia, valor y saldo | Cruce por referencia exacta, después por valor y fecha dentro de la ventana configurada, después por valor; clasifica cada partida abierta | Por cuenta: saldo según banco, consignaciones en tránsito, cheques pendientes de cobro, notas bancarias sin registrar y saldo según libros, con la diferencia sin explicar (debe ser cero); partidas abiertas por antigüedad (0–30, 31–60, 61–90 y más de 90 días) |
| 4 | `account-reconcile` | `10-contabilidad/`: el mayor y `auxiliares/` de cuentas por cobrar, cuentas por pagar, inventarios, activos fijos e intercompañías | La lógica de `bank-reconcile`: el saldo del mayor contra el del auxiliar de cada cuenta, y las partidas abiertas con su antigüedad | Por cuenta: saldo según mayor, saldo según auxiliar, la diferencia y las partidas que la explican por antigüedad; las cuentas cuya conciliación no se actualizó en el periodo |
| 5 | `ops-reconcile` | Cada carpeta de `70-operaciones/interfaces/`: el archivo del core y lo contabilizado, por lote; y las cuentas puente de la configuración con su auxiliar y su responsable | Cruce lote por lote por su identificación; antigüedad de cada partida puente contra el plazo configurado | Por interfaz: lotes y valor del core y de contabilidad, con los lotes sin contabilizar, contabilizados dos veces, por otro valor o sin origen; por cuenta puente: responsable, saldo y partidas por antigüedad |
| 6 | `acquirer-check` | Cada carpeta de `70-operaciones/adquirentes/`: ventas y liquidación; la tarifa pactada en `00-referencia/tarifas-adquirentes` | Cada lote vendido contra su liquidación y su plazo; el neto contra el bruto menos comisión, retención y contracargo; la comisión contra la tarifa | Por adquirente: lo vendido, el neto liquidado, la comisión y la tarifa, con los lotes sin liquidar, los netos que no cuadran y las comisiones sobre la tarifa |
| 7 | `ledger-check` | `10-contabilidad/`: balance de comprobación y libro mayor; el plan de cuentas de `00-referencia/` | Débitos contra créditos; saldo inicial más movimientos contra saldo final; mayor contra balance, cuenta por cuenta; saldos contrarios a la naturaleza que declara el plan de cuentas de la organización | El cuadre general; las diferencias por cuenta con su monto; las cuentas con saldo contrario a su naturaleza |
| 8 | `einvoice-check` | `30-facturacion/` y los registros contables de las cuentas que la configuración asocia a ventas y compras | Procesa cada XML con la estructura oficial (F-01, F-04, F-13, F-16, F-19); cruza por número, NIT, RUC, RUT o RFC y valor, y detecta duplicados por CUFE, clave de acceso, serie y número o folio | Facturas sin registro, registros sin factura, diferencias de valor o de impuesto, duplicados; sin opinión fiscal: lo que es criterio tributario queda como pregunta para la persona |
| 9 | `audit-pack` | `50-auditoria/` y la ficha | Cruza cada requerimiento con su respuesta y sus soportes | El índice del paquete: requerimiento, respuesta, soporte citado y estado (respondido con soporte, respondido sin soporte, sin responder, vencido); no mueve ni copia archivos |
| 10 | `finance-wake` | La configuración y la ficha | Decide qué toca según la cadencia: a diario durante la ventana del cierre, semanal fuera de ella | Lo que corrió y lo que encontró; si no toca nada, se calla |
| 11 | `share-findings` | El rastro local de las corridas de este agente, en `.criterio/corridas/` | El código arma un resumen sin datos —el plugin y su versión, cada comando con cuántas veces corrió y su duración mediana, cada señal por su código con cuántas veces salió— y pregunta siempre si se quiere compartir; nada se envía (decisión 0025) | El resumen tal cual y, con un sí, el enlace a la plantilla de hallazgo del repositorio, que abre la persona |
<!-- /cfo:comandos-clara -->

### La conciliación contable

La conciliación de cuentas contra sus auxiliares —cuentas por cobrar, cuentas por pagar,
inventarios, activos fijos, intercompañías— es trabajo del contralor, así que es de Clara y de
este plugin, no de otro: es `account-reconcile`, con la lógica de `bank-reconcile`. La
consolidación de varias entidades queda fuera de la primera versión.

## Los comandos de Tomás, en orden de importancia

`budget-setup` va primero por la misma razón que `finance-setup`. Tomás no recalcula la
contabilidad: toma la ejecución de `10-contabilidad/`, la lleva a cada línea con el mapeo de la
organización y la pone al lado del presupuesto aprobado. La proyección siempre sale con su
supuesto escrito, y la decisión del comité la toma una persona.

<!-- cfo:comandos-tomas · generado por scripts/familias.py; no se edita a mano -->
| # | Comando | Entrada | Proceso (lo calcula el código) | Reporte |
|---|---|---|---|---|
| 0 | `budget-setup` | La carpeta raíz. Preguntas: entidad, año presupuestal, áreas o centros de costo con su responsable, la versión aprobada y su acta, el mapeo de cuentas a líneas presupuestales (en `00-referencia/`), los umbrales de desviación y, si la organización usa la familia PMO, dónde están sus fichas | Inventario de `10-aprobado/` a `40-actas/` y de los periodos con `10-contabilidad/`; identifica la versión aprobada por su acta; compara la carpeta con la estructura recomendada; no crea, mueve ni renombra nada | Configuración guardada; inventario por carpeta (qué hay, qué falta, qué está fuera de su lugar y dónde iría); la versión aprobada que tomó y el acta que la sostiene; la primera ficha de cada área |
| 1 | `budget-scan` | `presupuesto-<AAAA>/` completo y `10-contabilidad/` de cada periodo del año | Extrae cada documento con su huella; solo reprocesa lo que cambió; lleva lo ejecutado y lo comprometido a su línea con el mapeo de `00-referencia/`; actualiza cada ficha con la cita de cada dato | Qué cambió; qué se agregó a cada ficha; las señales nuevas; lo que no se pudo procesar y por qué, incluido el gasto que no tiene línea en el mapeo |
| 2 | `variance-report` | Las fichas al corte y la versión aprobada vigente; si la organización usa la familia PMO, el presupuesto de cada proyecto en su ficha | Por área, línea y cuenta: aprobado, ejecutado, comprometido y disponible (aprobado menos ejecutado menos comprometido); la desviación del ejecutado contra el aprobado acumulado al corte, con su distribución mensual si existe, y si no existe lo dice; el presupuesto de cada proyecto contra el asignado al área | La tabla por área ordenada por desviación; las líneas sobre el umbral; el gasto sin línea presupuestal; los proyectos cuyo presupuesto no cuadra con el del área; estado declarado por el área contra estado evidenciado |
| 3 | `forecast` | La ejecución al corte, `20-compromisos/` y la proyección de cada área en `30-proyecciones/` | Dos proyecciones calculadas, cada una con su supuesto escrito: al ritmo (el ejecutado más el mayor entre el promedio mensual por los meses que faltan y lo comprometido) y al plan (el ejecutado más lo que falta del aprobado según su distribución mensual); las compara con la proyección que entregó el área | Por área: aprobado, la proyección del área y las dos calculadas, con la diferencia de cada una; las áreas cuya proyección supera lo aprobado; las proyecciones que no se actualizaron en los días configurados |
| 4 | `transfer-log` | Las versiones de `10-aprobado/` y las actas de `40-actas/` | Compara cada versión con la anterior, línea por línea: cada cambio de valor es un traslado, una adición o una reducción; lo cruza con el acta que lo aprueba por fecha, valor y líneas de origen y destino | El registro: fecha, origen, destino, valor, acta y estado (con acta, sin acta, acta sin cambio aplicado); los traslados dejan igual el total, y las adiciones y reducciones se muestran aparte |
| 5 | `capex-check` | `presupuesto-<año>/50-inversion/`: cada proyecto con lo aprobado, lo ejecutado y su acta adicional | Compara lo ejecutado de cada proyecto con lo aprobado y busca el acta de la diferencia | Cada proyecto con lo aprobado, lo ejecutado y lo disponible |
| 6 | `budget-committee-pack` | Las fichas, `variance-report`, `forecast` y `transfer-log` del corte, y el acta del comité anterior en `40-actas/` | Arma los puntos de decisión: líneas sobre el umbral, proyecciones sobre lo aprobado, traslados sin acta y los compromisos del comité anterior con su evidencia | El paquete en el formato común: cada decisión con su cifra, su cita y quién la toma; los compromisos del acta anterior con su estado; no recomienda la decisión |
| 7 | `budget-wake` | La configuración y las fichas | Decide qué toca según la cadencia: cuando aparece un periodo nuevo en `10-contabilidad/`, antes de cada comité y una vez por semana para los compromisos | Lo que corrió y lo que encontró; si no toca nada, se calla |
| 8 | `share-findings` | El rastro local de las corridas de este agente, en `.criterio/corridas/` | El código arma un resumen sin datos —el plugin y su versión, cada comando con cuántas veces corrió y su duración mediana, cada señal por su código con cuántas veces salió— y pregunta siempre si se quiere compartir; nada se envía (decisión 0025) | El resumen tal cual y, con un sí, el enlace a la plantilla de hallazgo del repositorio, que abre la persona |
<!-- /cfo:comandos-tomas -->

## Los comandos de Áurea, en orden de importancia

Áurea comparte con Clara el motor, la carpeta y el periodo ([ADR 0016](../../docs/decisions/0016-tesoreria-tercer-agente-cfo.md)): toma los extractos que ella concilia y calcula los covenants desde el balance que ella cierra. Nunca mueve dinero ni entra a un portal bancario.

<!-- cfo:comandos-aurea · generado por scripts/familias.py; no se edita a mano -->
| # | Comando | Entrada | Proceso (lo calcula el código) | Reporte |
|---|---|---|---|---|
| 0 | `treasury-setup` | La carpeta raíz, la misma de Clara y Tomás. Preguntas: entidad y periodo, las cuentas en otra moneda, los umbrales de desviación, de vencimiento y del margen del covenant, dónde guarda el estado y los términos | Inventario de lo que hay: qué cuentas tienen extracto en `20-bancos`, si hay programa de pagos y flujo en `60-tesoreria` y si `00-referencia` trae la política, la matriz de firmas, el registro de la deuda y los covenants; no crea, mueve ni renombra nada | Configuración guardada; inventario por carpeta; la primera posición de caja |
| 1 | `treasury-scan` | Los extractos de `20-bancos`, el programa de pagos y el flujo proyectado de `60-tesoreria`, la política, la matriz, el registro de la deuda y los covenants de `00-referencia`, y el balance de `10-contabilidad` | Procesa cada tabla con su huella; solo reprocesa lo que cambió; calcula las siete señales | Qué cambió; las señales nuevas; lo que no se pudo procesar y por qué |
| 2 | `cash-position` | Los extractos del periodo, el flujo proyectado y la política | El último saldo de cada cuenta contra su mínimo y su proyección; la caja consolidada; la posición en otras monedas convertida con la tasa de la política | Por cuenta: saldo, mínimo, proyectado y desviación; la caja consolidada; la exposición por moneda contra su límite |
| 3 | `payment-check` | El programa de pagos, la política y la matriz de firmas | Cada pago contra las aprobaciones que pide la política para su monto y contra la facultad de cada quien lo aprobó | Por pago: valor, quién aprobó y cuántas aprobaciones pide; los que no las tienen y quién firmó sin facultad |
| 4 | `debt-watch` | El registro de la deuda, los covenants y el balance del periodo que cierra Clara | Los días que le faltan a cada obligación e inversión; cada covenant calculado desde el balance, contra su límite | Los covenants con su valor, su límite y su estado; las obligaciones por vencimiento |
| 5 | `collections-check` | `60-tesoreria/recaudo/` del periodo: recaudos, aplicación, cartera y gestiones; cupos, días de mora y límites de contacto en la política | Cada pago contra su aplicación; la cartera por edades contra el cupo y los días de mora; cada gestión contra su promesa, el horario y la frecuencia de la política | Recaudo recibido y aplicado, cartera por tramos de mora y gestiones, con los pagos sin aplicar o mal aplicados, los clientes sobre el cupo, la mora sin gestión, las promesas incumplidas y los contactos fuera de la política |
| 6 | `treasury-wake` | La configuración y las tablas | Decide qué toca: los pagos de los próximos cinco días, las obligaciones que entran en su ventana de vencimiento y una revisión semanal | Lo que corrió y lo que encontró; si no toca nada, se calla |
| 7 | `share-findings` | El rastro local de las corridas de este agente, en `.criterio/corridas/` | El código arma un resumen sin datos —el plugin y su versión, cada comando con cuántas veces corrió y su duración mediana, cada señal por su código con cuántas veces salió— y pregunta siempre si se quiere compartir; nada se envía (decisión 0025) | El resumen tal cual y, con un sí, el enlace a la plantilla de hallazgo del repositorio, que abre la persona |
<!-- /cfo:comandos-aurea -->

## Lo que se reusa de la familia PMO

- `texto.py` para Word, Excel, PowerPoint, PDF y correo, y `terminos.py` para la aceptación de
  los términos, copiados como hoy entre plugins por `scripts/sincronizar.py`.
- La forma de la ficha: cita por dato, declarado contra evidenciado, «no encontrado» válido.
- Los términos por versión con su comprobante, el registro de versiones y las puertas de
  `scripts/verificar.py`.
- Rostrum, `criterio-server`, para publicar los reportes del cierre y del presupuesto (ADR 0010).

Lo nuevo es el motor propio, `finanzas.py`, con librería estándar: procesa las tablas y las
facturas directamente, y el agente extrae a la ficha solo lo que trae un documento escrito
([ADR 0008](../../docs/decisions/0008-cfo-motor-procesa-tablas.md)). Vive en `criterio-finance`
y se copia a `criterio-budget`.

## Cómo se prueba

Igual que la familia PMO: material sintético por industria con una clave que los agentes no ven
y entidades de control que no deben levantar ninguna señal. Está en `tests/criterio-cfo/`:
cuatro industrias —banca y retail en Colombia, cooperativas y minería en Ecuador— y un control
por país, con las facturas generadas con la estructura oficial de cada una. Cada señal de la
familia se siembra al menos una vez; qué se siembra y dónde, en
[`tests/criterio-cfo/EVIDENCIA.md`](../../tests/criterio-cfo/EVIDENCIA.md).

`tests/criterio-cfo/evaluar.py` corre el motor con la extracción correcta y compara cada señal
por su nombre y su clave: una de más cuenta igual que una de menos. La extracción del agente se
prueba en la ronda, sobre el mismo material. La familia se declara probada con una ronda completa.

## Cifras de terceros

<!-- cfo:cifras · generado por scripts/familias.py; no se edita a mano -->
Solo entran las verificadas, con fuente, año y muestra, y están en [`FUENTES.es.md`](FUENTES.es.md). Verificadas: C-01 (Ventana Research / ISG), C-02 (KPMG), C-03 (APQC), C-04 (Gartner), C-05 (Association for Financial Professionals).
<!-- /cfo:cifras -->

## Decisiones cerradas

- Los nombres de los agentes: Clara (contralora) y Tomás (FP&A). José, 2026-10-20.
- Los plugins: `criterio-finance` para Clara, el que ya estaba declarado, y `criterio-budget` para
  Tomás, dentro de la familia `criterio-cfo`. José, 2026-10-20.

## Decisiones de la construcción

Tomadas al construir, con su razón; cada una se puede revertir con una decisión nueva.

- **Las columnas de las exportaciones** se reconocen por su nombre y sus variantes; la que no se
  reconoce se pregunta y queda en `columns` de la configuración. No hay una plantilla por ERP: los
  nombres de los campos de Business Central (F-43) están entre las variantes, en inglés.
- **Los umbrales por defecto** están en `config.example.json` de cada plugin y el setup los
  propone como configuración, no como norma. En Colombia, la tolerancia de los valores es la
  holgura que el anexo de la DIAN permite: ±2,00 y ±5,00 en el IVA (F-01, 5.2.1).
- **La versión vigente del presupuesto** es la más reciente, salvo que la configuración fije
  otra; que cada cambio tenga su acta lo revisa `transfer-log`.
- **El checklist recomendado por industria** es un borrador del plugin, sin fuente normativa,
  y el reporte dice que no está aprobado hasta que una persona lo apruebe.
- **La estructura de carpetas** se sugiere y nunca se crea dentro de los documentos de la
  organización ([ADR 0007](../../docs/decisions/0007-estructura-recomendada.md)).

## Decisiones abiertas

1. ~~Sacar Rostrum de `criterio-portfolio` a un plugin propio compartido: el nombre y el momento.~~
   Cerrada en el [ADR 0010](../../docs/decisions/0010-rostrum-plugin-propio.md): `criterio-server`, en la 0.7.0.
2. Quién revisa el checklist recomendado de cada industria antes de proponerlo como algo más que
   un borrador.

<!-- eficiencia · generado por scripts/eficiencia.py desde eficiencia.json y el consumo medido; no se edita a mano -->
## La eficiencia, en cada cambio

Cada vez que se toca esta familia se mide su costo por comando contra la línea base, se ataca el comando más caro y se anota la palanca con el antes y el después. La puerta `scripts/eficiencia.py --check` falla si un comando cuesta más de 10 % sobre su línea base sin una razón escrita ([decisión 0039](../../docs/decisions/0039-la-eficiencia-en-cada-cambio-de-una-familia.md)).

Línea base del 2026-12-14: 12,38 M tokens por entidad, la suma de la mediana de sus 26 comandos medidos; la instalación es el 19 %.

Lo más caro: `budget-setup` 928 mil · `finance-setup` 794 mil · `close-scan` 714 mil.

Palancas aplicadas:
- 2026-12-16 · `budget-wake, finance-wake, treasury-wake`: El reloj procesa solo lo nuevo del barrido, sin escribir su reporte, y escribe y registra todos los reportes que tocan en una sola llamada al motor (reporte --what a,b --registrar) (antes, 301 mil tokens por comando, en mediana; el después se mide en la próxima ronda)
<!-- /eficiencia -->

<!-- cobertura · generado por scripts/cobertura.py desde la evidencia (decisión 0040); no se edita a mano -->
## La cobertura, en cada prueba

Cada prueba de esta familia abre al menos un país o una industria que sus agentes no habían probado, en el orden de la pirámide de todas las familias: primero lo que menos familias tienen ([decisión 0040](../../docs/decisions/0040-la-cobertura-en-cada-prueba.md)). Una ronda que no abre nada —una verificación, una corrección— lleva su justificación en `cobertura.json`, o la verificación falla.

- **Países probados:** 12 de 14: Colombia, Ecuador, Perú, Chile, México, Brasil, Argentina, Panamá, Guatemala, Costa Rica, Honduras, Paraguay.
- **Industrias probadas:** 9 de 15: banca, cooperativas, retail, minería, oil & gas, energía, construcción, logística, servicios.
- **Faltan, en el orden de la pirámide:** Estados Unidos (3 de 11 familias), Canadá (3 de 11 familias); seguros (5 de 11), sector público (5 de 11), telecomunicaciones (5 de 11), salud (6 de 11), manufactura (7 de 11), tecnología (7 de 11).
- **La próxima prueba lleva al menos una de estas celdas:** Estados Unidos · seguros; Canadá · sector público; Estados Unidos · telecomunicaciones.

<!-- /cobertura -->
