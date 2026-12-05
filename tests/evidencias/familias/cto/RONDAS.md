# criterio-cto · las rondas con el agente

<!-- generado por tests/ronda_familia.py resumen desde cada calificacion.json y defectos.json; no se edita a mano -->

Cada fila es una entidad del material corrida por los agentes con `tests/ronda_familia.py`, con un tope de tokens fijado antes de empezar. Las señales se comparan por su nombre y su clave contra la clave que el agente no ve; la extracción, campo por campo contra lo que traen los documentos escritos. En `repetidas/` están las corridas que se repitieron después de corregir un defecto, con su costo.

| Ronda | Carpeta | Material | Agentes | Señales | Extracción | Tokens |
|---|---|---|---|---|---|---|
| ronda-1 | [banca-co](ronda-1/banca-co/) | banca · CO | domingo, fausto | 36 de 36 · 0 de más | 70 de 70 | 7.01 M |
| ronda-1 | [control-co](ronda-1/control-co/) | control · CO | domingo, fausto | 0 de 0 · 0 de más | 33 de 33 | 6.43 M |
| ronda-1 | [control-mx](ronda-1/control-mx/) | control · MX | domingo, fausto | 0 de 0 · 0 de más | 33 de 33 | 6.51 M |
| ronda-1 | [retail-mx](ronda-1/retail-mx/) | retail · MX | domingo, fausto | 36 de 36 · 0 de más | 70 de 70 | 7.33 M |
| ronda-1 | [tecnologia-cl](ronda-1/tecnologia-cl/) | tecnologia · CL | domingo, fausto | 24 de 24 · 0 de más | 61 de 61 | 7.23 M |
| ronda-10 | [banca-co-en](ronda-10/banca-co-en/) | banca · CO | fausto · enfocada: changes-setup · en inglés: 1 de 1 reportes | 19 de 19 · 0 de más | 0 de 0 | 0.96 M |
| ronda-2 | [banca-pa](ronda-2/banca-pa/) | banca · PA | domingo, fausto | 24 de 24 · 0 de más | 61 de 61 | 6.65 M |
| ronda-3 | [banca-br](ronda-3/banca-br/) | banca · BR | domingo, fausto | 24 de 24 · 0 de más | 61 de 61 | 6.95 M |
| ronda-4 | [retail-pe](ronda-4/retail-pe/) | retail · PE | domingo, fausto | 24 de 24 · 0 de más | 61 de 61 | 7.40 M |
| ronda-4 | [tecnologia-ec](ronda-4/tecnologia-ec/) | tecnologia · EC | domingo, fausto | 24 de 24 · 0 de más | 61 de 61 | 6.70 M |
| ronda-5 | [telecomunicaciones-mx](ronda-5/telecomunicaciones-mx/) | telecomunicaciones · MX | domingo, fausto | 24 de 24 · 0 de más | 61 de 61 | 7.00 M |
| ronda-6 | [logistica-co](ronda-6/logistica-co/) | logistica · CO | domingo, fausto | 24 de 24 · 0 de más | 61 de 61 | 7.21 M |
| ronda-6 | [publica-co](ronda-6/publica-co/) | publica · CO | domingo, fausto | 24 de 24 · 0 de más | 61 de 61 | 6.63 M |
| ronda-6 | [servicios-pa](ronda-6/servicios-pa/) | servicios · PA | domingo, fausto | 24 de 24 · 0 de más | 61 de 61 | 6.84 M |
| ronda-7 | [energia-co](ronda-7/energia-co/) | energia · CO | domingo, fausto | 24 de 24 · 0 de más | 61 de 61 | 6.40 M |
| ronda-7 | [oil-gas-br](ronda-7/oil-gas-br/) | oil-gas · BR | domingo, fausto | 24 de 24 · 0 de más | 61 de 61 | 7.16 M |
| ronda-7 | [oil-gas-mx](ronda-7/oil-gas-mx/) | oil-gas · MX | domingo, fausto | 24 de 24 · 0 de más | 61 de 61 | 7.14 M |
| ronda-8 | [construccion-co](ronda-8/construccion-co/) | construccion · CO | domingo, fausto | 24 de 24 · 0 de más | 61 de 61 | 7.32 M |
| ronda-8 | [salud-pa](ronda-8/salud-pa/) | salud · PA | domingo, fausto | 24 de 24 · 0 de más | 61 de 61 | 7.14 M |
| ronda-9 | [banca-pa](ronda-9/banca-pa/) | banca · PA | domingo, fausto · enfocada: exit-check, problem-check | 2 de 2 · 0 de más | 0 de 0 | 2.24 M + 7.71 M repetidos |
| ronda-9 | [control-mx](ronda-9/control-mx/) | control · MX | domingo, fausto · enfocada: exit-check, problem-check | 0 de 0 · 0 de más | 0 de 0 | 2.29 M |

## Los defectos que encontraron

Cada uno con su origen y el commit que lo corrige, desde `defectos.json`. Se da por verificado solo cuando una corrida posterior a la corrección da lo esperado.

| Id | Ronda | Carpeta | Origen | Qué pasó | Corrección | Commit | Estado |
|---|---|---|---|---|---|---|---|
| CTO-1 | 1 | control-co | las instrucciones del agente | El acta del comité de cambios decía «el comité lo aprueba», y change-record pedía la autoridad «en las palabras del acta»: Fausto la registró como «el comité» en tres aprobaciones, en lugar de «Comité de cambios». | change-record pide la autoridad por su nombre: si el acta dice «el comité», es el comité del título del acta. El escaneo de cambios, corrido otra vez con la instrucción corregida, da los 33 datos bien. | 7c512b56 | corregido y verificado |
| CTO-2 | 9 | banca-pa | los datos de prueba | La política de cambios no decía desde cuántos incidentes de un servicio se abre un problema: el umbral estaba solo en la clave. Fausto no lo supuso y no comparó. | La política del material dice el umbral, como lo diría la de una organización. La ronda siguiente reveló un segundo defecto (CTO-3). | 32b40768 | corregido y verificado |
| CTO-3 | 9 | banca-pa | las instrucciones del agente | Con la política corregida, changes-setup pedía solo los dos plazos que nombraba y dejó fuera recurrence_count: problem-check siguió sin umbral. | changes-setup, technology-policy y la configuración de ejemplo nombran recurrence_count; assets-setup nombra también exit_test_months. Corrido otra vez, 2 de 2. | 37cb546e | corregido y verificado |
