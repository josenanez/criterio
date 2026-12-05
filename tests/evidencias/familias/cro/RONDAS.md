# criterio-cro · las rondas con el agente

<!-- generado por tests/ronda_familia.py resumen desde cada calificacion.json y defectos.json; no se edita a mano -->

Cada fila es una entidad del material corrida por los agentes con `tests/ronda_familia.py`, con un tope de tokens fijado antes de empezar. Las señales se comparan por su nombre y su clave contra la clave que el agente no ve; la extracción, campo por campo contra lo que traen los documentos escritos. En `repetidas/` están las corridas que se repitieron después de corregir un defecto, con su costo.

| Ronda | Carpeta | Material | Agentes | Señales | Extracción | Tokens |
|---|---|---|---|---|---|---|
| ronda-1 | [banca-co](ronda-1/banca-co/) | banca · CO | casandra, severo | 12 de 12 · 0 de más | 7 de 7 | 6.14 M |
| ronda-1 | [control-br](ronda-1/control-br/) | control · BR | casandra, severo | 0 de 0 · 0 de más | 7 de 7 | 6.44 M |
| ronda-1 | [control-co](ronda-1/control-co/) | control · CO | casandra, severo | 0 de 0 · 0 de más | 7 de 7 | 6.38 M |
| ronda-1 | [cooperativa-br](ronda-1/cooperativa-br/) | cooperativa · BR | casandra, severo | 6 de 6 · 0 de más | 7 de 7 | 7.02 M |
| ronda-1 | [seguros-pe](ronda-1/seguros-pe/) | seguros · PE | casandra, severo | 6 de 6 · 0 de más | 7 de 7 | 6.72 M |
| ronda-10 | [banca-co](ronda-10/banca-co/) | banca · CO | severo · enfocada: model-check | 2 de 2 · 0 de más | 0 de 0 | 1.39 M + 1.23 M repetidos |
| ronda-10 | [control-br](ronda-10/control-br/) | control · BR | severo · enfocada: model-check | 0 de 0 · 0 de más | 0 de 0 | 1.42 M |
| ronda-10 | [seguros-cl](ronda-10/seguros-cl/) | seguros · CL | severo · enfocada: model-check | 2 de 2 · 0 de más | 0 de 0 | 1.32 M |
| ronda-11 | [banca-mx](ronda-11/banca-mx/) | banca · MX | casandra · enfocada: rcsa-check | 2 de 2 · 0 de más | 0 de 0 | 1.12 M |
| ronda-11 | [control-co](ronda-11/control-co/) | control · CO | casandra · enfocada: rcsa-check | 0 de 0 · 0 de más | 0 de 0 | 1.24 M |
| ronda-12 | [banca-co-en](ronda-12/banca-co-en/) | banca · CO | severo · enfocada: appetite-setup · en inglés: 1 de 1 reportes | 18 de 18 · 0 de más | 0 de 0 | 0.94 M |
| ronda-2 | [banca-co](ronda-2/banca-co/) | banca · CO | casandra, severo | 34 de 34 · 0 de más | 17 de 17 | 6.66 M |
| ronda-2 | [control-br](ronda-2/control-br/) | control · BR | casandra, severo | 0 de 0 · 0 de más | 20 de 20 | 6.66 M |
| ronda-2 | [control-co](ronda-2/control-co/) | control · CO | casandra, severo | 0 de 0 · 0 de más | 20 de 20 | 6.70 M |
| ronda-2 | [cooperativa-br](ronda-2/cooperativa-br/) | cooperativa · BR | casandra, severo | 23 de 23 · 0 de más | 17 de 17 | 6.77 M |
| ronda-2 | [seguros-pe](ronda-2/seguros-pe/) | seguros · PE | casandra, severo | 23 de 23 · 0 de más | 17 de 17 | 6.50 M |
| ronda-3 | [banca-mx](ronda-3/banca-mx/) | banca · MX | casandra, severo | 23 de 23 · 0 de más | 17 de 17 | 6.79 M |
| ronda-4 | [banca-ec](ronda-4/banca-ec/) | banca · EC | casandra, severo | 23 de 23 · 0 de más | 17 de 17 | 6.81 M |
| ronda-5 | [banca-pa](ronda-5/banca-pa/) | banca · PA | casandra, severo | 23 de 23 · 0 de más | 17 de 17 | 7.20 M |
| ronda-5 | [seguros-cl](ronda-5/seguros-cl/) | seguros · CL | casandra, severo | 23 de 23 · 0 de más | 17 de 17 | 6.63 M |
| ronda-6 | [energia-cl](ronda-6/energia-cl/) | energia · CL | casandra, severo | 23 de 23 · 0 de más | 17 de 17 | 6.92 M |
| ronda-7 | [oil-gas-co](ronda-7/oil-gas-co/) | oil-gas · CO | casandra, severo | 24 de 24 · 0 de más | 17 de 17 | 6.91 M |
| ronda-8 | [mineria-co](ronda-8/mineria-co/) | mineria · CO | casandra, severo | 24 de 24 · 0 de más | 17 de 17 | 6.35 M |
| ronda-9 | [fase3-ar](ronda-9/fase3-ar/) | banca · AR | casandra, severo | 7 de 7 · 0 de más | 0 de 0 | 6.66 M |
| ronda-9 | [fase3-cr](ronda-9/fase3-cr/) | banca · CR | casandra, severo | 7 de 7 · 0 de más | 0 de 0 | 7.21 M |
| ronda-9 | [fase3-gt](ronda-9/fase3-gt/) | banca · GT | casandra, severo | 7 de 7 · 0 de más | 0 de 0 | 7.40 M |
| ronda-9 | [fase3-hn](ronda-9/fase3-hn/) | banca · HN | casandra, severo | 7 de 7 · 0 de más | 0 de 0 | 6.88 M |
| ronda-9 | [fase3-py](ronda-9/fase3-py/) | banca · PY | casandra, severo | 7 de 7 · 0 de más | 0 de 0 | 6.92 M |

## Los defectos que encontraron

Cada uno con su origen y el commit que lo corrige, desde `defectos.json`. Se da por verificado solo cuando una corrida posterior a la corrección da lo esperado.

| Id | Ronda | Carpeta | Origen | Qué pasó | Corrección | Commit | Estado |
|---|---|---|---|---|---|---|---|
| CRO-1 | 10 | banca-co | los datos de prueba | Los meses de validación de un modelo según su riesgo estaban solo en la clave, y appetite-setup no los pedía. Severo no comparó las fechas de validación. | Una política de riesgo de modelo en el material dice los plazos, y appetite-setup pide models.validation_months. Corrido otra vez, 2 de 2. | 2460c5ad | corregido y verificado |
