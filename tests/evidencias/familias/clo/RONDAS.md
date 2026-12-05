# criterio-clo · las rondas con el agente

<!-- generado por tests/ronda_familia.py resumen desde cada calificacion.json y defectos.json; no se edita a mano -->

Cada fila es una entidad del material corrida por los agentes con `tests/ronda_familia.py`, con un tope de tokens fijado antes de empezar. Las señales se comparan por su nombre y su clave contra la clave que el agente no ve; la extracción, campo por campo contra lo que traen los documentos escritos. En `repetidas/` están las corridas que se repitieron después de corregir un defecto, con su costo.

| Ronda | Carpeta | Material | Agentes | Señales | Extracción | Tokens |
|---|---|---|---|---|---|---|
| ronda-1 | [banca](ronda-1/banca/) | banca · CO | constanza, fidel | 10 de 10 · 0 de más | 132 de 132 | 7.49 M + 0.39 M repetidos |
| ronda-1 | [control-co](ronda-1/control-co/) | control · CO | constanza, fidel | 0 de 0 · 0 de más | 126 de 132 | 7.91 M + 2.06 M repetidos |
| ronda-1 | [control-co-fidel](ronda-1/control-co-fidel/) | control · CO | fidel | 0 de 0 · 0 de más | 128 de 128 | 3.71 M |
| ronda-10 | [banca-gt](ronda-10/banca-gt/) | banca · GT | constanza, fidel | 10 de 10 · 0 de más | 132 de 132 | 2.97 M |
| ronda-10 | [control-gt](ronda-10/control-gt/) | control · GT | constanza, fidel | 0 de 0 · 0 de más | 132 de 132 | 3.59 M |
| ronda-10 | [retail-gt](ronda-10/retail-gt/) | retail · GT | constanza, fidel | 10 de 10 · 0 de más | 132 de 132 | 3.33 M |
| ronda-11 | [banca-cr](ronda-11/banca-cr/) | banca · CR | constanza, fidel | 10 de 10 · 0 de más | 132 de 132 | 3.33 M |
| ronda-11 | [control-cr](ronda-11/control-cr/) | control · CR | constanza, fidel | 0 de 0 · 0 de más | 132 de 132 | 3.62 M |
| ronda-11 | [publica-cr](ronda-11/publica-cr/) | publica · CR | fidel | 3 de 3 · 0 de más | 152 de 152 | 1.98 M |
| ronda-11 | [retail-cr](ronda-11/retail-cr/) | retail · CR | constanza, fidel | 10 de 10 · 0 de más | 153 de 153 | 3.63 M |
| ronda-12 | [banca-hn](ronda-12/banca-hn/) | banca · HN | constanza, fidel | 10 de 10 · 0 de más | 132 de 132 | 2.98 M |
| ronda-12 | [control-hn](ronda-12/control-hn/) | control · HN | constanza, fidel | 0 de 0 · 0 de más | 132 de 132 | 3.54 M |
| ronda-12 | [publica-hn](ronda-12/publica-hn/) | publica · HN | fidel | 2 de 2 · 0 de más | 152 de 152 | 1.95 M |
| ronda-12 | [retail-hn](ronda-12/retail-hn/) | retail · HN | constanza, fidel | 10 de 10 · 0 de más | 153 de 153 | 3.29 M |
| ronda-13 | [banca-py](ronda-13/banca-py/) | banca · PY | constanza, fidel | 10 de 10 · 0 de más | 132 de 132 | 3.66 M |
| ronda-13 | [control-py](ronda-13/control-py/) | control · PY | constanza, fidel | 0 de 0 · 0 de más | 132 de 132 | 3.36 M |
| ronda-13 | [retail-py](ronda-13/retail-py/) | retail · PY | constanza, fidel | 10 de 10 · 0 de más | 132 de 132 | 3.20 M |
| ronda-14 | [publica-py](ronda-14/publica-py/) | publica · PY | constanza, fidel | 3 de 3 · 0 de más | 156 de 156 | 7.19 M + 0.59 M repetidos |
| ronda-15 | [retail-py-eficiencia](ronda-15/retail-py-eficiencia/) | retail · PY | constanza, fidel | 10 de 10 · 0 de más | 132 de 132 | 6.74 M |
| ronda-16 | [publica-gt](ronda-16/publica-gt/) | publica · GT | constanza, fidel | 2 de 2 · 0 de más | 156 de 156 | 6.79 M |
| ronda-17 | [construccion-hn](ronda-17/construccion-hn/) | construccion · HN | constanza, fidel | 10 de 10 · 0 de más | 132 de 132 | 6.62 M |
| ronda-17 | [oil-gas-ar](ronda-17/oil-gas-ar/) | oil-gas · AR | constanza, fidel | 10 de 10 · 0 de más | 132 de 132 | 6.71 M |
| ronda-17 | [salud-cr](ronda-17/salud-cr/) | salud · CR | constanza, fidel | 10 de 10 · 0 de más | 132 de 132 | 6.78 M |
| ronda-18 | [banca](ronda-18/banca/) | banca · CO | constanza, fidel · enfocada: board-minutes, due-diligence, litigation-watch | 4 de 4 · 0 de más | 0 de 0 | 3.21 M + 3.06 M repetidos |
| ronda-18 | [control-co](ronda-18/control-co/) | control · CO | constanza, fidel · enfocada: board-minutes, due-diligence, litigation-watch | 0 de 0 · 0 de más | 0 de 0 | 3.14 M |
| ronda-18 | [cooperativas](ronda-18/cooperativas/) | cooperativas · EC | constanza, fidel · enfocada: board-minutes, due-diligence, litigation-watch | 3 de 3 · 0 de más | 0 de 0 | 3.33 M + 3.51 M repetidos |
| ronda-18 | [oil-gas-ar](ronda-18/oil-gas-ar/) | oil-gas · AR | constanza, fidel · enfocada: board-minutes, due-diligence, litigation-watch | 2 de 2 · 0 de más | 0 de 0 | 2.66 M |
| ronda-18 | [retail](ronda-18/retail/) | retail · CO | constanza, fidel · enfocada: board-minutes, due-diligence, litigation-watch | 2 de 2 · 0 de más | 0 de 0 | 2.88 M |
| ronda-19 | [banca-en](ronda-19/banca-en/) | banca · CO | fidel · enfocada: legal-setup · en inglés: 1 de 1 reportes | 7 de 7 · 0 de más | 0 de 0 | 0.96 M |
| ronda-2 | [banca](ronda-2/banca/) | banca · CO | constanza, fidel | 10 de 10 · 0 de más | 131 de 132 | 7.93 M |
| ronda-2 | [control-co](ronda-2/control-co/) | control · CO | constanza, fidel | 0 de 0 · 0 de más | 128 de 132 | 5.30 M |
| ronda-2 | [control-ec](ronda-2/control-ec/) | control · EC | constanza, fidel | 0 de 0 · 0 de más | 134 de 134 | 7.72 M |
| ronda-2 | [cooperativas](ronda-2/cooperativas/) | cooperativas · EC | constanza, fidel | 9 de 9 · 0 de más | 153 de 153 | 7.83 M |
| ronda-2 | [mineria](ronda-2/mineria/) | mineria · EC | constanza, fidel | 9 de 9 · 0 de más | 130 de 132 | 7.72 M |
| ronda-2 | [retail](ronda-2/retail/) | retail · CO | constanza, fidel | 9 de 9 · 0 de más | 132 de 132 | 7.22 M |
| ronda-3 | [control-co-verificacion](ronda-3/control-co-verificacion/) | control · CO | constanza, fidel | 0 de 0 · 0 de más | 131 de 132 | 7.52 M |
| ronda-3 | [mineria-fidel](ronda-3/mineria-fidel/) | mineria · EC | fidel | 4 de 4 · 0 de más | 128 de 128 | 3.47 M |
| ronda-4 | [banca-pe](ronda-4/banca-pe/) | banca · PE | constanza, fidel | 10 de 10 · 0 de más | 132 de 132 | 3.22 M |
| ronda-4 | [control-cl](ronda-4/control-cl/) | control · CL | constanza, fidel | 0 de 0 · 0 de más | 132 de 132 | 3.28 M |
| ronda-4 | [control-pe](ronda-4/control-pe/) | control · PE | constanza, fidel | 0 de 0 · 0 de más | 131 de 132 | 3.17 M |
| ronda-4 | [control-pe-fidel](ronda-4/control-pe-fidel/) | control · PE | fidel | 0 de 0 · 0 de más | 128 de 128 | 1.78 M |
| ronda-4 | [mineria-cl](ronda-4/mineria-cl/) | mineria · CL | constanza, fidel | 9 de 9 · 0 de más | 132 de 132 | 3.06 M |
| ronda-4 | [mineria-pe](ronda-4/mineria-pe/) | mineria · PE | constanza, fidel | 9 de 9 · 0 de más | 153 de 153 | 3.58 M |
| ronda-4 | [retail-cl](ronda-4/retail-cl/) | retail · CL | constanza, fidel | 9 de 9 · 0 de más | 132 de 132 | 3.52 M |
| ronda-5 | [banca-mx](ronda-5/banca-mx/) | banca · MX | constanza, fidel | 10 de 10 · 0 de más | 132 de 132 | 3.64 M |
| ronda-5 | [control-mx](ronda-5/control-mx/) | control · MX | constanza, fidel | 0 de 0 · 0 de más | 131 de 132 | 3.08 M |
| ronda-5 | [control-mx-fidel](ronda-5/control-mx-fidel/) | control · MX | fidel | 0 de 0 · 0 de más | 128 de 128 | 2.03 M |
| ronda-5 | [retail-mx](ronda-5/retail-mx/) | retail · MX | constanza, fidel | 10 de 10 · 0 de más | 132 de 132 | 3.33 M |
| ronda-6 | [banca-br](ronda-6/banca-br/) | banca · BR | constanza, fidel | 10 de 10 · 0 de más | 132 de 132 | 3.33 M |
| ronda-6 | [control-br](ronda-6/control-br/) | control · BR | constanza, fidel | 0 de 0 · 0 de más | 132 de 132 | 3.11 M |
| ronda-6 | [retail-br](ronda-6/retail-br/) | retail · BR | constanza, fidel | 10 de 10 · 0 de más | 132 de 132 | 2.88 M |
| ronda-7 | [publica-br](ronda-7/publica-br/) | publica · BR | fidel | 4 de 4 · 0 de más | 150 de 152 | 1.86 M |
| ronda-7 | [publica-br-2](ronda-7/publica-br-2/) | publica · BR | fidel | 4 de 4 · 0 de más | 152 de 152 | 1.84 M |
| ronda-7 | [publica-cl](ronda-7/publica-cl/) | publica · CL | fidel | 3 de 3 · 0 de más | 152 de 152 | 1.81 M |
| ronda-7 | [publica-co](ronda-7/publica-co/) | publica · CO | fidel | 5 de 5 · 0 de más | 151 de 152 | 1.91 M |
| ronda-7 | [publica-ec](ronda-7/publica-ec/) | publica · EC | fidel | 2 de 2 · 0 de más | 152 de 152 | 2.16 M |
| ronda-7 | [publica-mx](ronda-7/publica-mx/) | publica · MX | fidel | 3 de 3 · 0 de más | 152 de 152 | 2.08 M |
| ronda-7 | [publica-pe](ronda-7/publica-pe/) | publica · PE | fidel | 2 de 2 · 0 de más | 152 de 152 | 1.86 M |
| ronda-8 | [banca-ar](ronda-8/banca-ar/) | banca · AR | constanza, fidel | 10 de 10 · 0 de más | 132 de 132 | 3.09 M |
| ronda-8 | [control-ar](ronda-8/control-ar/) | control · AR | constanza, fidel | 0 de 0 · 0 de más | 132 de 132 | 3.00 M |
| ronda-8 | [publica-ar](ronda-8/publica-ar/) | publica · AR | fidel | 5 de 5 · 0 de más | 152 de 152 | 2.08 M |
| ronda-8 | [retail-ar](ronda-8/retail-ar/) | retail · AR | constanza, fidel | 10 de 10 · 0 de más | 132 de 132 | 3.32 M |
| ronda-9 | [banca-pa](ronda-9/banca-pa/) | banca · PA | constanza, fidel | 10 de 10 · 0 de más | 132 de 132 | 3.41 M |
| ronda-9 | [control-pa](ronda-9/control-pa/) | control · PA | constanza, fidel | 0 de 0 · 0 de más | 132 de 132 | 3.24 M |
| ronda-9 | [publica-pa](ronda-9/publica-pa/) | publica · PA | fidel | 4 de 4 · 0 de más | 152 de 152 | 1.72 M |
| ronda-9 | [retail-pa](ronda-9/retail-pa/) | retail · PA | constanza, fidel | 10 de 10 · 0 de más | 153 de 153 | 3.50 M |

## Los defectos que encontraron

Cada uno con su origen y el commit que lo corrige, desde `defectos.json`. Se da por verificado solo cuando una corrida posterior a la corrección da lo esperado.

| Id | Ronda | Carpeta | Origen | Qué pasó | Corrección | Commit | Estado |
|---|---|---|---|---|---|---|---|
| CLO-1 | 1 | banca | el código | Constanza no tomaba las fichas de Fidel del estado compartido cuando la configuración no las nombraba, y las rutas de las fichas no se resolvían desde la carpeta de .criterio. | Constanza las toma del estado compartido y las rutas se resuelven desde .criterio. El estado del cumplimiento se repitió en banca: 10 de 10 señales. | f80f39f | corregido y verificado |
| CLO-2 | 1 | — | el arnés de prueba | La calificación contaba señales de un periodo distinto del de la clave y las preguntas que el agente escribe de suyo. | La ronda califica solo el periodo de la clave y no las preguntas propias del agente. Verificado en la ronda 2: ninguna señal de más en las seis entidades. | f80f39f | corregido y verificado |
| CLO-3 | 1 | control-co | el código | Constanza usó la configuración de Fidel: el motor no rechazaba la configuración de otro agente. | El motor rechaza la configuración de otro agente y familias.py comprueba que cada carpeta sea la de familia.json. Verificado en la ronda 2: Constanza trabajó con la suya en cinco entidades. | 4df0442 | corregido y verificado |
| CLO-4 | 1 | control-co | las instrucciones del agente | Fidel dejaba fuera de la ficha las obligaciones que vencen al final del contrato, como el informe final o el acta de liquidación: faltó una en cada uno de los cinco contratos. | La skill de la ficha pide todas las obligaciones con fecha, en el orden de sus cláusulas. Fidel se corrió de nuevo sobre el control: 128 de 128 datos; en la ronda 2, todas las obligaciones de los seis materiales están en las fichas. | df6a04b | corregido y verificado |
| CLO-5 | 1 | control-co | el arnés de prueba | La calificación compara la cita como texto: Constanza citó «línea 5» y la clave «punto 1», que son el mismo renglón del boletín. Por eso el control da 126 de 132 y no 127. | La calificación acepta la cita que señala el mismo renglón del mismo archivo que la clave. Verificado volviendo a calificar la salida original del control de Colombia de la ronda 1 con la calificación corregida: la cita «línea 5» cuenta como bien y el resultado pasa de 126 a 127 de 132. En la ronda 3, Constanza citó «punto 1». | db293b9 | corregido y verificado |
| CLO-6 | 2 | control-co | las instrucciones del agente | En el control de Colombia, Constanza no escribió su configuración: el setup decía «deja la configuración escrita» sin decir que la escribe el agente, y ella paró porque ningún comando del motor la crea. Sin configuración, sus comandos no calcularon nada: los 4 datos de la ficha del periodo faltan, y ese control no prueba sus falsas alarmas en esta ronda. | Los cuatro setup (Clara, Tomás, Fidel y Constanza) dicen que la configuración la escribe el agente con la forma de config.example.json, que init prepara el estado y config la valida. Verificado en la ronda 3: Constanza escribió su configuración en el control de Colombia y su ficha del periodo trae los 4 datos. | f075160 | corregido y verificado |
| CLO-7 | 2 | mineria | la clave de respuestas | La clave de un contrato sin la firma de la contraparte seguía listando a la contraparte como firmante. Fidel, con razón, listó solo a quien firmó. | El generador deja en la clave solo a quien firmó; cambia únicamente la clave de minería. Verificado en la ronda 3: Fidel sobre minería, 128 de 128 datos. | f075160 | corregido y verificado |
| CLO-8 | 2 | mineria | las instrucciones del agente | En ese mismo contrato, Fidel dejó vacía la fecha de firma: la skill no decía qué fecha va cuando solo firmó una parte. | La skill de la ficha dice que la fecha es la de la firma que trae el documento, aunque sea de una sola parte, y que signed_by_both dice que falta la otra. Verificado en la ronda 3: Fidel sobre minería, 128 de 128 datos. | f075160 | corregido y verificado |
| CLO-9 | 2 | banca | el arnés de prueba | El mismo caso que CFO-4: la clave dice «Reporte de operaciones al oficial de cumplimiento» y Fidel escribió «Reporte de operaciones del periodo al oficial de cumplimiento». La calificación lo cuenta como error porque compara el texto contenido, no el sentido. Se repitió en la ronda 3, en el control de Colombia: es el único dato que falló ahí (131 de 132). | La misma corrección que CFO-4. Verificado volviendo a calificar las salidas originales: banca de la ronda 2, 132 de 132, y el control de Colombia de la ronda 3, 132 de 132; las demás entidades no cambian. | 96935cc | corregido y verificado |
| CLO-10 | 4 | control-pe | las instrucciones del agente | En un contrato cuyo otrosí movió la terminación del 2027-06-30 al 2027-12-31, Fidel dejó el informe final y el acta de liquidación con la fecha original. La terminación sí quedó bien: solo la obligación atada a ella no la siguió. | La skill de la ficha dice que una obligación atada a la terminación vence en la terminación vigente, la del último otrosí. Fidel se corrió de nuevo sobre el control de Perú: 128 de 128 datos; las entidades de Chile, corridas ya con la corrección, dan 132 de 132. | 9a616a3 | corregido y verificado |
| CLO-11 | 5 | control-mx | las instrucciones del agente | La misma falla de CLO-10 en el control de México: el otrosí movió la terminación del 2027-06-30 al 2027-12-31 y Fidel dejó el informe final con la fecha original. La causa estaba en la skill de la ficha: decía que esa fecha es «la misma que va en `end`», y `end` es la terminación original. | La skill dice ahora que la fecha es la del `new_end` del último otrosí, no la de `end`; el motor dice como problema de la ficha una obligación que vence en la terminación original cuando un otrosí la movió, y `contract-scan` la corrige antes de calcular. Fidel se corrió de nuevo sobre el control de México: 128 de 128 datos. | c482f137 | corregido y verificado |
| CLO-12 | 6 | control-br | el arnés de prueba | Constanza citó la norma del boletim en su línea, y la clave la cita por su «item 1», como lo numera un documento en portugués. El arnés sabía resolver un «punto» numerado, no un «item», y calificó la cita como distinta. | Una cita a un «item» numerado señala el mismo renglón que su «punto». La corrida del control de Brasil se volvió a calificar, sin repetir comandos: 132 de 132 datos. | ebe223e1 | corregido y verificado |
| CLO-13 | 7 | publica-co | la clave de respuestas | La clave guardaba la modalidad de cada contrato público como la dice la constancia, «licitación pública», y el skill la define como «licitación» o «directa»: Fidel la escribió como el skill y se calificó como mal en los doce contratos de Colombia y Ecuador. Además, en el contrato sin constancia de publicación la clave traía el sistema y la modalidad, que ningún documento de ese contrato dice. | La clave guarda la modalidad como la define el skill y, sin constancia, nada de lo público. El arnés acepta la modalidad dicha en cada país —licitação, trato directo, contratação direta—. Las seis corridas de la ronda se volvieron a calificar con la clave corregida, sin repetir comandos. | eb3f4f4e | corregido y verificado |
| CLO-14 | 7 | publica-br | las instrucciones del agente | En Brasil, en el contrato sin comprovante de divulgação, Fidel tomó el portal —PNCP— de la política de contratación y la citó como fuente de la publicación. La política dice dónde publica la entidad, no que haya publicado ese contrato. El skill solo decía que la fecha iba en null. | El skill dice que, sin constancia, el sistema, la fecha, la modalidad y la cita van en null, y que no se toman de la política. Se repitieron la instalación y el procesamiento de Fidel en la entidad pública de Brasil: los cuatro datos del contrato sin comprovante quedaron en null, y la corrida dio 4 de 4 señales y 152 de 152 datos. | eb3f4f4e | corregido y verificado |
| CLO-15 | 14 | publica-py | las instrucciones del agente | En la norma nueva del boletín, que es un Markdown con puntos numerados, Constanza citó «p. 1» donde el documento dice punto 1. El ejemplo del skill solo mostraba citas de PDF con su página, y «p.» se lee como página. | El skill dice con qué unidad se cita cada documento —la página en un PDF, el punto en un Markdown o un Word con puntos numerados, la hoja y la fila en una hoja de cálculo— y que «p.» es siempre página. Se repitió el procesamiento de Constanza en la entidad pública de Paraguay: 156 de 156 datos. | — | corregido y verificado |
| CLO-16 | 18 | banca, cooperativas | los datos de prueba | Los plazos de la debida diligencia —actualización por riesgo, consulta en listas y gestión de alertas— estaban solo en la clave, y compliance-setup no los pedía. Constanza no los tomó de la norma por su cuenta y solo comparó la aprobación de las PEP. | Un manual de debida diligencia en el material dice los plazos, y compliance-setup pide due_diligence. Corridas otra vez, 4 de 4 y 3 de 3. | 2460c5ad | corregido y verificado |
