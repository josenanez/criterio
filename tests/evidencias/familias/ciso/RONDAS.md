# criterio-ciso · las rondas con el agente

<!-- generado por tests/ronda_familia.py resumen desde cada calificacion.json y defectos.json; no se edita a mano -->

Cada fila es una entidad del material corrida por los agentes con `tests/ronda_familia.py`, con un tope de tokens fijado antes de empezar. Las señales se comparan por su nombre y su clave contra la clave que el agente no ve; la extracción, campo por campo contra lo que traen los documentos escritos. En `repetidas/` están las corridas que se repitieron después de corregir un defecto, con su costo.

| Ronda | Carpeta | Material | Agentes | Señales | Extracción | Tokens |
|---|---|---|---|---|---|---|
| ronda-1 | [banca-co](ronda-1/banca-co/) | banca · CO | alexis, amparo, guillermo | 25 de 25 · 0 de más | 8 de 8 | 5.28 M |
| ronda-1 | [control-co](ronda-1/control-co/) | control · CO | alexis, amparo, guillermo | 0 de 0 · 0 de más | 8 de 8 | 5.31 M |
| ronda-1 | [control-mx](ronda-1/control-mx/) | control · MX | alexis, amparo, guillermo | 0 de 0 · 0 de más | 8 de 8 | 5.19 M |
| ronda-1 | [retail-mx](ronda-1/retail-mx/) | retail · MX | alexis, amparo, guillermo | 25 de 25 · 0 de más | 8 de 8 | 5.09 M |
| ronda-1 | [salud-pe](ronda-1/salud-pe/) | salud · PE | alexis, amparo, guillermo | 25 de 25 · 0 de más | 8 de 8 | 6.05 M |
| ronda-1 | [tecnologia-cl](ronda-1/tecnologia-cl/) | tecnologia · CL | alexis, amparo, guillermo | 25 de 25 · 0 de más | 8 de 8 | 5.01 M |
| ronda-10 | [fase3-ar](ronda-10/fase3-ar/) | banca · AR | alexis, amparo, guillermo | 11 de 11 · 0 de más | 0 de 0 | 11.56 M |
| ronda-10 | [fase3-cr](ronda-10/fase3-cr/) | banca · CR | alexis, amparo, guillermo | 11 de 11 · 0 de más | 0 de 0 | 11.82 M |
| ronda-10 | [fase3-gt](ronda-10/fase3-gt/) | banca · GT | alexis, amparo, guillermo | 11 de 11 · 0 de más | 0 de 0 | 12.16 M |
| ronda-10 | [fase3-hn](ronda-10/fase3-hn/) | banca · HN | alexis, amparo, guillermo | 11 de 11 · 0 de más | 0 de 0 | 11.54 M |
| ronda-10 | [fase3-py](ronda-10/fase3-py/) | banca · PY | alexis, amparo, guillermo | 11 de 11 · 0 de más | 0 de 0 | 12.68 M |
| ronda-11 | [banca-co](ronda-11/banca-co/) | banca · CO | amparo, guillermo · enfocada: backup-check, pentest-check | 3 de 3 · 0 de más | 0 de 0 | 2.53 M |
| ronda-11 | [control-co](ronda-11/control-co/) | control · CO | amparo, guillermo · enfocada: backup-check, pentest-check | 0 de 0 · 0 de más | 0 de 0 | 2.42 M |
| ronda-12 | [banca-co](ronda-12/banca-co/) | banca · CO | alexis · enfocada: exceptions-check | 2 de 2 · 0 de más | 0 de 0 | 1.80 M |
| ronda-12 | [control-mx](ronda-12/control-mx/) | control · MX | alexis · enfocada: exceptions-check | 0 de 0 · 0 de más | 0 de 0 | 1.72 M |
| ronda-12 | [seguros-cl](ronda-12/seguros-cl/) | seguros · CL | alexis · enfocada: exceptions-check | 2 de 2 · 0 de más | 0 de 0 | 1.32 M |
| ronda-13 | [banca-co-en](ronda-13/banca-co-en/) | banca · CO | alexis · enfocada: security-setup · en inglés: 1 de 1 reportes | 10 de 10 · 0 de más | 0 de 0 | 1.58 M |
| ronda-14 | [banca-co](ronda-14/banca-co/) | banca · CO | alexis, amparo, guillermo · enfocada: breach-check, identity-check, resilience-scan, scan-coverage, unpatchable-check, vuln-scan | 10 de 10 · 0 de más | 0 de 0 | 4.20 M |
| ronda-14 | [banca-co-en](ronda-14/banca-co-en/) | banca · CO | alexis, amparo, guillermo · enfocada: breach-check, identity-check, resilience-scan, scan-coverage, unpatchable-check, vuln-scan · en inglés: 9 de 9 reportes | 10 de 10 · 0 de más | 0 de 0 | 4.11 M |
| ronda-14 | [control-co](ronda-14/control-co/) | control · CO | alexis, amparo, guillermo · enfocada: breach-check, identity-check, resilience-scan, scan-coverage, unpatchable-check, vuln-scan | 0 de 0 · 0 de más | 0 de 0 | 3.86 M |
| ronda-14 | [seguros-cl](ronda-14/seguros-cl/) | seguros · CL | alexis, amparo, guillermo · enfocada: breach-check, identity-check, resilience-scan, scan-coverage, unpatchable-check, vuln-scan | 5 de 5 · 0 de más | 0 de 0 | 3.89 M |
| ronda-15 | [banca-co](ronda-15/banca-co/) | banca · CO | alexis, amparo, guillermo · enfocada: breach-check, identity-check, resilience-scan, scan-coverage, unpatchable-check, vuln-scan | 10 de 10 · 0 de más | 0 de 0 | 4.19 M |
| ronda-15 | [banca-co-en](ronda-15/banca-co-en/) | banca · CO | alexis, amparo, guillermo · enfocada: breach-check, identity-check, resilience-scan, scan-coverage, unpatchable-check, vuln-scan · en inglés: 9 de 9 reportes | 10 de 10 · 0 de más | 0 de 0 | 3.80 M |
| ronda-15 | [control-co](ronda-15/control-co/) | control · CO | alexis, amparo, guillermo · enfocada: breach-check, identity-check, resilience-scan, scan-coverage, unpatchable-check, vuln-scan | 0 de 0 · 0 de más | 0 de 0 | 3.66 M |
| ronda-2 | [control-cl](ronda-2/control-cl/) | control · CL | alexis, amparo, guillermo | 0 de 0 · 0 de más | 8 de 8 | 4.55 M |
| ronda-2 | [control-pe](ronda-2/control-pe/) | control · PE | alexis, amparo, guillermo | 0 de 0 · 0 de más | 8 de 8 | 5.19 M |
| ronda-2 | [energia-pe](ronda-2/energia-pe/) | energia · PE | alexis, amparo, guillermo | 25 de 25 · 0 de más | 8 de 8 | 5.03 M |
| ronda-2 | [seguros-cl](ronda-2/seguros-cl/) | seguros · CL | alexis, amparo, guillermo | 23 de 23 · 0 de más | 8 de 8 | 5.36 M |
| ronda-3 | [banca-co-eficiencia](ronda-3/banca-co-eficiencia/) | banca · CO | alexis, amparo, guillermo | 25 de 25 · 0 de más | 8 de 8 | 11.44 M |
| ronda-4 | [banca-br](ronda-4/banca-br/) | banca · BR | alexis, amparo, guillermo | 26 de 26 · 0 de más | 8 de 8 | 11.19 M |
| ronda-5 | [banca-ec](ronda-5/banca-ec/) | banca · EC | alexis, amparo, guillermo | 25 de 25 · 0 de más | 141 de 141 | 11.26 M |
| ronda-6 | [banca-pa](ronda-6/banca-pa/) | banca · PA | alexis, amparo, guillermo | 25 de 25 · 0 de más | 141 de 141 | 11.59 M |
| ronda-7 | [oil-gas-co](ronda-7/oil-gas-co/) | oil-gas · CO | alexis, amparo, guillermo | 25 de 25 · 0 de más | 141 de 141 | 11.92 M |
| ronda-8 | [mineria-cl](ronda-8/mineria-cl/) | mineria · CL | alexis, amparo, guillermo | 25 de 25 · 0 de más | 141 de 141 | 10.98 M |
| ronda-8 | [oil-gas-br](ronda-8/oil-gas-br/) | oil-gas · BR | alexis, amparo, guillermo | 26 de 26 · 0 de más | 141 de 141 | 11.37 M |
| ronda-9 | [construccion-pa](ronda-9/construccion-pa/) | construccion · PA | alexis, amparo, guillermo | 23 de 23 · 0 de más | 141 de 141 | 10.77 M |
| ronda-9 | [logistica-co](ronda-9/logistica-co/) | logistica · CO | alexis, amparo, guillermo | 25 de 25 · 0 de más | 141 de 141 | 11.78 M |
| ronda-9 | [publica-pa](ronda-9/publica-pa/) | publica · PA | alexis, amparo, guillermo | 25 de 25 · 0 de más | 141 de 141 | 10.80 M |
| ronda-9 | [telecomunicaciones-co](ronda-9/telecomunicaciones-co/) | telecomunicaciones · CO | alexis, amparo, guillermo | 25 de 25 · 0 de más | 141 de 141 | 11.70 M |

## Los defectos que encontraron

Cada uno con su origen y el commit que lo corrige, desde `defectos.json`. Se da por verificado solo cuando una corrida posterior a la corrección da lo esperado.

| Id | Ronda | Carpeta | Origen | Qué pasó | Corrección | Commit | Estado |
|---|---|---|---|---|---|---|---|
| CISO-1 | 1 | banca-co | el arnés de prueba | La clave esperaba en la ficha de Amparo la lista de lo revisado vacía, y Amparo no escribió el campo porque no revisó nada que descartar. El arnés lo calificó como mal, aunque las dos formas dicen lo mismo. | El arnés da por buena una lista que la clave espera vacía cuando la ficha no la trae. Se volvió a calificar la corrida de banca de Colombia, sin repetir comandos: 8 de 8 datos. | 2777ad04 | corregido y verificado |
| CISO-2 | 1 | banca-co | el código | Las corridas de Alexis, Guillermo y Amparo no dejaban su página ni su registro en `.criterio/corridas/`: el hook se disparaba, pero el rastro no sabía cuál era el área de los plugins de la CISO, ni de los de la CCO. No cambiaba ninguna señal ni ningún dato; Rostrum no tenía qué mostrar de esas corridas. | El rastro conoce el área y el nombre de los cinco plugins, con su prueba, y la sincronización falla si un plugin con el hook no está en el rastro. La entidad de control de Colombia, armada después de la corrección, dejó sus corridas. | 2777ad04 | corregido y verificado |
| CISO-3 | 1 | control-co | las instrucciones del agente | En las dos entidades de control, Alexis anotó en la lista de lo revisado las credenciales, la llave y el respaldo que el motor excluye. No los abrió —su motivo dice «no se abre»—, pero la lista dejó de ser lo que se miró y se descartó, y el dato se calificó como mal. | El skill de la ficha de Alexis, y el de la de Amparo, dicen que lo que el motor excluye no va a esa lista: ya lo lista `seguridad.py excluidos`, que es lo que cita el reporte. Se repitieron la instalación y el barrido de Alexis en los dos controles: 8 de 8 datos en cada uno. | 3bd3af0e | corregido y verificado |
| CISO-4 | 1 | banca-co | el código | Guillermo lo reportó en su instalación: `convertir` dejó en el caché una copia en texto de un archivo de credenciales que el motor ya había excluido. El agente no la abrió, pero la exclusión de credenciales, llaves y respaldos tiene que valer también para la conversión. | `convertir` recibe del motor de la CISO la lista de excluidos y no abre ni copia ninguno: van al manifiesto como no convertidos, con su motivo. La prueba del motor lo exige. Se verificó con el motor instalado después de la corrección, sobre el control de Colombia: la credencial quedó en el manifiesto como excluida y sin copia. | 21363181 | corregido y verificado |
| CISO-5 | 10 | fase3-cr | la clave de respuestas | La clave del analista, escrita antes de correr, daba la revocación sin ejecutar de Costa Rica a la cuenta USR-302, por un reemplazo de códigos; el paquete la da a USR-202, en los cuatro países. Alexis la señaló bien. | La clave dice USR-202 en Costa Rica, Paraguay y Honduras, y la ronda de Costa Rica se volvió a calificar sin repetir comandos: 11 de 11 señales, ninguna de más. | daf0ae22 | corregido y verificado |
