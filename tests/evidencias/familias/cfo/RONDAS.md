# criterio-cfo · las rondas con el agente

<!-- generado por tests/ronda_familia.py resumen desde cada calificacion.json y defectos.json; no se edita a mano -->

Cada fila es una entidad del material corrida por los agentes con `tests/ronda_familia.py`, con un tope de tokens fijado antes de empezar. Las señales se comparan por su nombre y su clave contra la clave que el agente no ve; la extracción, campo por campo contra lo que traen los documentos escritos. En `repetidas/` están las corridas que se repitieron después de corregir un defecto, con su costo.

| Ronda | Carpeta | Material | Agentes | Señales | Extracción | Tokens |
|---|---|---|---|---|---|---|
| ronda-1 | [banca](ronda-1/banca/) | banca · CO | clara, tomas | 13 de 13 · 0 de más | 8 de 8 | 8.78 M + 0.82 M repetidos |
| ronda-1 | [control-co](ronda-1/control-co/) | control · CO | clara, tomas | 0 de 0 · 0 de más | 8 de 8 | 8.54 M |
| ronda-10 | [control-gt](ronda-10/control-gt/) | control · GT | aurea, clara, tomas | 0 de 0 · 0 de más | 8 de 8 | 3.89 M |
| ronda-10 | [mineria-gt](ronda-10/mineria-gt/) | mineria · GT | aurea, clara, tomas | 12 de 12 · 0 de más | 9 de 9 | 4.25 M |
| ronda-10 | [retail-gt](ronda-10/retail-gt/) | retail · GT | aurea, clara, tomas | 12 de 12 · 0 de más | 8 de 8 | 4.54 M |
| ronda-11 | [banca-cr](ronda-11/banca-cr/) | banca · CR | aurea, clara, tomas | 13 de 13 · 0 de más | 9 de 9 | 3.99 M |
| ronda-11 | [control-cr](ronda-11/control-cr/) | control · CR | aurea, clara, tomas | 0 de 0 · 0 de más | 8 de 8 | 3.92 M |
| ronda-11 | [retail-cr](ronda-11/retail-cr/) | retail · CR | aurea, clara, tomas | 12 de 12 · 0 de más | 8 de 8 | 3.94 M |
| ronda-12 | [banca-hn](ronda-12/banca-hn/) | banca · HN | aurea, clara, tomas | 14 de 14 · 0 de más | 213 de 213 | 4.48 M |
| ronda-12 | [control-hn](ronda-12/control-hn/) | control · HN | aurea, clara, tomas | 0 de 0 · 0 de más | 212 de 212 | 5.51 M |
| ronda-12 | [retail-hn](ronda-12/retail-hn/) | retail · HN | aurea, clara, tomas | 13 de 13 · 0 de más | 200 de 200 | 4.41 M |
| ronda-13 | [banca-py](ronda-13/banca-py/) | banca · PY | aurea, clara, tomas | 16 de 16 · 0 de más | 8 de 8 | 4.41 M |
| ronda-13 | [control-py](ronda-13/control-py/) | control · PY | aurea, clara, tomas | 0 de 0 · 0 de más | 8 de 8 | 3.77 M |
| ronda-13 | [retail-py](ronda-13/retail-py/) | retail · PY | aurea, clara, tomas | 12 de 12 · 0 de más | 8 de 8 | 3.92 M |
| ronda-14 | [bc-mx](ronda-14/bc-mx/) | retail · MX | aurea, clara, tomas | 9 de 9 · 0 de más | 8 de 8 | 10.75 M |
| ronda-15 | [bc-mx-eficiencia](ronda-15/bc-mx-eficiencia/) | retail · MX | aurea, clara, tomas | 9 de 9 · 0 de más | 8 de 8 | 10.52 M |
| ronda-16 | [construccion-ar](ronda-16/construccion-ar/) | construccion · AR | aurea, clara, tomas | 14 de 14 · 0 de más | 8 de 8 | 11.03 M |
| ronda-16 | [logistica-py](ronda-16/logistica-py/) | logistica · PY | aurea, clara, tomas | 10 de 10 · 0 de más | 9 de 9 | 10.37 M |
| ronda-16 | [servicios-gt](ronda-16/servicios-gt/) | servicios · GT | aurea, clara, tomas | 11 de 11 · 0 de más | 8 de 8 | 10.82 M |
| ronda-17 | [energia-cr](ronda-17/energia-cr/) | energia · CR | aurea, clara, tomas | 15 de 15 · 0 de más | 8 de 8 | 9.95 M |
| ronda-17 | [oil-gas-ar](ronda-17/oil-gas-ar/) | oil-gas · AR | aurea, clara, tomas | 14 de 14 · 0 de más | 8 de 8 | 10.31 M |
| ronda-17 | [oil-gas-pe](ronda-17/oil-gas-pe/) | oil-gas · PE | aurea, clara, tomas | 12 de 12 · 0 de más | 8 de 8 | 11.11 M |
| ronda-18 | [banca](ronda-18/banca/) | banca · CO | aurea, clara · enfocada: acquirer-check, collections-check, ops-reconcile | 5 de 5 · 0 de más | 0 de 0 | 2.72 M |
| ronda-18 | [banca-pe](ronda-18/banca-pe/) | banca · PE | aurea, clara · enfocada: acquirer-check, collections-check, ops-reconcile | 3 de 3 · 0 de más | 0 de 0 | 3.35 M |
| ronda-18 | [control-co](ronda-18/control-co/) | control · CO | aurea, clara · enfocada: acquirer-check, collections-check, ops-reconcile | 0 de 0 · 0 de más | 0 de 0 | 2.74 M |
| ronda-18 | [cooperativas](ronda-18/cooperativas/) | cooperativas · EC | aurea, clara · enfocada: acquirer-check, collections-check, ops-reconcile | 4 de 4 · 0 de más | 0 de 0 | 2.83 M + 5.16 M repetidos |
| ronda-18 | [mineria](ronda-18/mineria/) | mineria · EC | aurea, clara · enfocada: acquirer-check, collections-check, ops-reconcile | 2 de 2 · 0 de más | 0 de 0 | 2.80 M |
| ronda-18 | [retail](ronda-18/retail/) | retail · CO | aurea, clara · enfocada: acquirer-check, collections-check, ops-reconcile | 5 de 5 · 0 de más | 0 de 0 | 2.69 M |
| ronda-19 | [banca](ronda-19/banca/) | banca · CO | tomas · enfocada: capex-check | 2 de 2 · 0 de más | 0 de 0 | 1.33 M |
| ronda-19 | [control-mx](ronda-19/control-mx/) | control · MX | tomas · enfocada: capex-check | 0 de 0 · 0 de más | 0 de 0 | 1.52 M |
| ronda-2 | [banca](ronda-2/banca/) | banca · CO | clara, tomas | 13 de 13 · 0 de más | 8 de 8 | 8.40 M |
| ronda-2 | [control-co](ronda-2/control-co/) | control · CO | clara, tomas | 0 de 0 · 0 de más | 8 de 8 | 8.39 M |
| ronda-2 | [control-ec](ronda-2/control-ec/) | control · EC | clara, tomas | 0 de 0 · 0 de más | 8 de 8 | 8.52 M |
| ronda-2 | [cooperativas](ronda-2/cooperativas/) | cooperativas · EC | clara, tomas | 11 de 11 · 0 de más | 8 de 8 | 9.17 M |
| ronda-2 | [mineria](ronda-2/mineria/) | mineria · EC | clara, tomas | 11 de 11 · 0 de más | 8 de 9 | 9.70 M |
| ronda-2 | [retail](ronda-2/retail/) | retail · CO | clara, tomas | 10 de 10 · 0 de más | 8 de 8 | 8.82 M |
| ronda-20 | [banca-en](ronda-20/banca-en/) | banca · CO | clara · enfocada: finance-setup · en inglés: 1 de 1 reportes | 11 de 11 · 0 de más | 0 de 0 | 0.83 M |
| ronda-21 | [banca](ronda-21/banca/) | banca · CO | aurea, clara, tomas | 23 de 23 · 0 de más | 8 de 8 | 7.28 M |
| ronda-21 | [banca-en](ronda-21/banca-en/) | banca · CO | aurea, clara, tomas · en inglés: 6 de 6 reportes | 23 de 23 · 0 de más | 8 de 8 | 2.29 M |
| ronda-21 | [control-co](ronda-21/control-co/) | control · CO | aurea, clara, tomas | 0 de 0 · 0 de más | 8 de 8 | 2.34 M |
| ronda-3 | [banca](ronda-3/banca/) | banca · CO | aurea, clara, tomas | 16 de 16 · 0 de más | 8 de 8 | 3.81 M |
| ronda-3 | [banca-pe](ronda-3/banca-pe/) | banca · PE | aurea, clara, tomas | 12 de 12 · 0 de más | 8 de 8 | 4.79 M + 4.44 M repetidos |
| ronda-3 | [control-pe](ronda-3/control-pe/) | control · PE | aurea, clara, tomas | 0 de 0 · 0 de más | 8 de 8 | 3.92 M |
| ronda-3 | [mineria-pe](ronda-3/mineria-pe/) | mineria · PE | aurea, clara, tomas | 12 de 12 · 0 de más | 9 de 9 | 4.68 M |
| ronda-4 | [banca](ronda-4/banca/) | banca · CO | aurea, clara, tomas | 16 de 16 · 0 de más | 8 de 8 | 4.67 M |
| ronda-4 | [banca-pe](ronda-4/banca-pe/) | banca · PE | aurea, clara, tomas | 12 de 12 · 0 de más | 8 de 8 | 4.21 M + 1.13 M repetidos |
| ronda-4 | [control-co](ronda-4/control-co/) | control · CO | aurea, clara, tomas | 0 de 0 · 0 de más | 8 de 8 | 3.86 M |
| ronda-4 | [control-ec](ronda-4/control-ec/) | control · EC | aurea, clara, tomas | 0 de 0 · 0 de más | 8 de 8 | 3.81 M |
| ronda-4 | [control-pe](ronda-4/control-pe/) | control · PE | aurea, clara, tomas | 0 de 0 · 0 de más | 8 de 8 | 4.33 M |
| ronda-4 | [cooperativas](ronda-4/cooperativas/) | cooperativas · EC | aurea, clara, tomas | 14 de 14 · 0 de más | 8 de 8 | 4.20 M + 1.59 M repetidos |
| ronda-4 | [mineria](ronda-4/mineria/) | mineria · EC | aurea, clara, tomas | 14 de 14 · 0 de más | 9 de 9 | 4.56 M |
| ronda-4 | [mineria-pe](ronda-4/mineria-pe/) | mineria · PE | aurea, clara, tomas | 12 de 12 · 0 de más | 9 de 9 | 4.09 M |
| ronda-4 | [retail](ronda-4/retail/) | retail · CO | aurea, clara, tomas | 12 de 12 · 0 de más | 8 de 8 | 4.30 M + 2.73 M repetidos |
| ronda-5 | [control-cl](ronda-5/control-cl/) | control · CL | aurea, clara, tomas | 0 de 0 · 0 de más | 8 de 8 | 4.48 M |
| ronda-5 | [mineria-cl](ronda-5/mineria-cl/) | mineria · CL | aurea, clara, tomas | 12 de 12 · 0 de más | 8 de 8 | 4.03 M |
| ronda-5 | [retail-cl](ronda-5/retail-cl/) | retail · CL | aurea, clara, tomas | 14 de 14 · 0 de más | 8 de 8 | 4.15 M |
| ronda-6 | [banca-mx](ronda-6/banca-mx/) | banca · MX | aurea, clara, tomas | 16 de 16 · 0 de más | 8 de 8 | 4.30 M |
| ronda-6 | [control-mx](ronda-6/control-mx/) | control · MX | aurea, clara, tomas | 0 de 0 · 0 de más | 8 de 8 | 4.43 M |
| ronda-6 | [retail-mx](ronda-6/retail-mx/) | retail · MX | aurea, clara, tomas | 11 de 11 · 0 de más | 8 de 8 | 4.52 M |
| ronda-7 | [control-br](ronda-7/control-br/) | control · BR | aurea, clara, tomas | 0 de 0 · 0 de más | 7 de 8 | 4.32 M |
| ronda-7 | [mineria-br](ronda-7/mineria-br/) | mineria · BR | aurea, clara, tomas | 12 de 12 · 0 de más | 9 de 9 | 3.94 M |
| ronda-7 | [retail-br](ronda-7/retail-br/) | retail · BR | aurea, clara, tomas | 12 de 12 · 0 de más | 8 de 8 | 3.81 M |
| ronda-8 | [control-ar](ronda-8/control-ar/) | control · AR | aurea, clara, tomas | 0 de 0 · 0 de más | 8 de 8 | 3.83 M |
| ronda-8 | [mineria-ar](ronda-8/mineria-ar/) | mineria · AR | aurea, clara, tomas | 12 de 12 · 0 de más | 9 de 9 | 4.35 M |
| ronda-8 | [retail-ar](ronda-8/retail-ar/) | retail · AR | aurea, clara, tomas | 12 de 12 · 0 de más | 8 de 8 | 4.08 M |
| ronda-9 | [banca-pa](ronda-9/banca-pa/) | banca · PA | aurea, clara, tomas | 16 de 16 · 0 de más | 8 de 8 | 3.83 M |
| ronda-9 | [control-pa](ronda-9/control-pa/) | control · PA | aurea, clara, tomas | 0 de 0 · 0 de más | 8 de 8 | 4.65 M |
| ronda-9 | [retail-pa](ronda-9/retail-pa/) | retail · PA | aurea, clara, tomas | 11 de 11 · 0 de más | 8 de 8 | 4.33 M |

## Los defectos que encontraron

Cada uno con su origen y el commit que lo corrige, desde `defectos.json`. Se da por verificado solo cuando una corrida posterior a la corrección da lo esperado.

| Id | Ronda | Carpeta | Origen | Qué pasó | Corrección | Commit | Estado |
|---|---|---|---|---|---|---|---|
| CFO-1 | 1 | banca | las instrucciones del agente | Tomás proponía la ruta de las fichas de la PMO sin buscarlas antes, y el motor no avisaba cuando no encontraba ninguna. | Tomás busca las fichas antes de proponer la ruta y el motor dice cuando no hay ninguna. La instalación se repitió en banca y dio lo esperado. | 7ba9570 | corregido y verificado |
| CFO-2 | 1 | banca | el arnés de prueba | La calificación no igualaba una cifra escrita de otra forma y rechazaba un texto correcto con más detalle que la clave. | La calificación iguala las cifras y acepta el texto que contiene lo que pide la clave. Verificado en la ronda 2: 48 de 49 datos en las seis entidades. | 7ba9570 | corregido y verificado |
| CFO-3 | 1 | control-co | el código | Un cambio de carpeta del agente hacía que el motor escribiera el estado y las señales en otra parte: resolvía las rutas desde la sesión y no desde la carpeta de .criterio. | El motor resuelve las rutas desde la carpeta de .criterio y la calificación solo toma el estado que dice la configuración. Verificado en la ronda 2: ninguna señal de más en los dos controles. | 39e892d | corregido y verificado |
| CFO-4 | 2 | mineria | el arnés de prueba | La calificación compara el compromiso del comité como texto: la clave dice «Revisar el contrato de vigilancia» y Tomás escribió «Administración revisa el contrato de vigilancia antes del próximo comité», el mismo compromiso con el mismo responsable y la misma acta. Por eso minería da 8 de 9 y no 9. | La calificación acepta un what con las palabras de la clave, salvo la conjugación, solo cuando su cita y lo demás del registro coinciden. Verificado volviendo a calificar la salida original de minería de la ronda 2: 9 de 9 datos; las demás entidades no cambian. | 96935cc | corregido y verificado |
| CFO-5 | 3 | banca-pe | los datos de prueba | La cuenta en dólares solo estaba en la clave: ningún documento decía su moneda. Áurea lo dijo así en la instalación, dejó las monedas vacías y no levantó la exposición cambiaria. | Cada extracto del material trae su moneda, como lo imprime el banco, y el motor la toma del extracto cuando la configuración no la dice. Se repitió la instalación y el escaneo de Áurea en banca de Perú: levantó la exposición. | fe751d3 | corregido y verificado |
| CFO-6 | 3 | banca-pe | las instrucciones del agente | Tomás no llevó a la ficha el correo en que Administración dice que va dentro del presupuesto, y no se levantó la declaración contra la evidencia. En las otras entidades sí lo llevó. | El motor devuelve en record_issues cada escrito de proyecciones o actas que la ficha no cita, y el agente lo extrae o lo anota en reviewed con su motivo. Se repitió Tomás en banca de Perú: llevó el correo y levantó la señal. | fe751d3 | corregido y verificado |
| CFO-7 | 3 | banca-pe | las instrucciones del agente | Al repetir la instalación, Tomás fijó la versión 1 como aprobada porque ningún acta dice «se aprueba la versión 2», aunque la 2 nace de un traslado aprobado. Eso levantó 10 señales de más contra la versión de las proyecciones. | La instalación dice que la vigente es la versión más reciente y que cada cambio lo revisa el motor contra su acta; Tomás no fija la versión por su cuenta. Se repitió en banca de Perú: ninguna señal de más. | 67898bb | corregido y verificado |
| CFO-8 | 4 | cooperativas | las instrucciones del agente | En la instalación, Clara tomó como cuentas de compras las que empiezan por 51 y 53, por su nombre. La 5305 es de gastos financieros, y una comisión bancaria salió como compra sin factura electrónica: una señal de más. | El motor propone las cuentas que cruzan las facturas desde los datos —las del mayor que registran el número de una factura del periodo—, y Clara no agrega por su cuenta un prefijo que ninguna factura sostiene. Con esa propuesta el motor da exactamente la clave en las nueve entidades. Se repitió la instalación y el escaneo de Clara en cooperativas: ninguna señal de más. | d4afcde | corregido y verificado |
| CFO-9 | 4 | retail | los datos de prueba | Clara agregó inventarios a las cuentas que se concilian, sin auxiliar en ningún periodo, y salió una conciliación desactualizada de más. Ningún documento decía cuáles se concilian cada mes: la clave lo daba por sabido. | El material trae los auxiliares de agosto, como los tiene un área financiera, y Clara propone las cuentas con auxiliar en este periodo o en el anterior. Se repitió la instalación y el escaneo de Clara en retail: ninguna señal de más. | d4afcde | corregido y verificado |
| CFO-10 | 4 | banca-pe | los datos de prueba | La política de prueba traía la tasa del dólar en 1, y Áurea dedujo de ahí que la moneda funcional era el dólar. La cuenta en dólares dejó de ser extranjera y no se levantó la exposición cambiaria. | La tasa de referencia del material es del orden de la real para la moneda de la entidad, y Áurea toma la moneda funcional de la entidad, no de la política. Se repitió la instalación y el escaneo de Áurea en banca de Perú y en retail: levantó la exposición en las dos. | d4afcde | corregido y verificado |
| CFO-11 | 7 | retail-br | la clave de respuestas | La clave de las entidades de Brasil traducía al portugués valores que la ficha guarda igual en cualquier idioma —el estado declarado del cierre, el «dentro» de un área y el estado de un compromiso del comité—. Clara y Tomás los escribieron como los define el skill, y se calificaron como mal. | La clave guarda esos valores como los define el skill, y el arnés acepta el mismo valor dicho en portugués. Las tres corridas de Brasil se volvieron a calificar con la clave corregida, sin repetir comandos. | f30c3846 | corregido y verificado |
| CFO-12 | 12 | banca-hn | el código | En la instalación de Honduras, `cuentas` no propuso ninguna cuenta: buscaba las facturas en XML, y las de Honduras son documentos que el agente extrae a la ficha. Clara dedujo las cuentas del mayor y acertó, pero sin el respaldo del motor. | `cuentas` toma las facturas de Honduras de la ficha del cierre con `--state`, y sin ellas dice que primero se extraen; la instalación lo pide así. Los reportes dicen «en la factura», no «en el XML», cuando la factura es un documento. Se verificó en retail de Honduras, instalada después de la corrección: las cuentas salieron de las facturas de la ficha. | 0ec883e8 | corregido y verificado |
| CFO-13 | 18 | cooperativas | las instrucciones del agente | finance-setup no preguntaba por las cuentas puente o por aplicar, y ops-reconcile pedía no deducirlas del nombre: sin nadie que respondiera, Clara cerró sin accounts.suspense y no revisó la 2905. | finance-setup pregunta por accounts.suspense, propuesta desde el balance o el auxiliar y registrada con la confirmación de la persona. La corrida siguiente reveló CFO-14. | 00045852 | corregido y verificado |
| CFO-14 | 18 | cooperativas | el código | Clara registró la cuenta puente con el nombre de su auxiliar, «2905-por-aplicar», y el motor buscaba la cuenta por ese texto completo: no encontró el auxiliar. | El motor toma cada cuenta por su código («2905-por-aplicar» es la 2905), y finance-setup pide registrarla así. Corrido otra vez, 4 de 4. | f4eab63f | corregido y verificado |
