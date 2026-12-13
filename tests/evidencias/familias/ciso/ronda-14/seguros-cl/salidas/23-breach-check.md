# /criterio-resilience:breach-check 

Los términos estaban vigentes (versión 1.6, aceptada con la versión 2.5.0 del plugin), así que no hizo falta registrar una aceptación nueva. Corrí el reporte de `breach-check` para 2026-10 con fecha de corte 2026-10-15.

**Señal para atender:** en INC-SEG-103 la primera evidencia de la intrusión es del 2026-07-08 y se detectó el 2026-09-22. Pasaron 76 días y el umbral es de 30, o sea 46 días de más. Las fuentes son `70-incidentes/INC-SEG-103_informe.docx` (línea de tiempo) y `70-incidentes/INC-SEG-103_forense.pdf`.

| Incidente | Días adentro | Robo de datos y alcance | Plazo de publicación | Decisión del comité | Servicios restringidos |
|---|---|---|---|---|---|
| INC-SEG-101 | 1 | — | — | — | Sistema de pólizas |
| INC-SEG-103 | 76 | sí: datos de contacto de clientes, 18.400 registros | 2026-10-30 | 2026-10-05 | Base de clientes |

El reporte marca como señal solo la permanencia de INC-SEG-103. No marca ninguna falta de decisión del comité ni de plan de continuidad.

**Excluidos sin abrir:** `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`.

**Corrida registrada:** el motor la guardó como `2026-10-15-breach-check-1` y la salida quedó en `estado-seguridad/965123456-seguros-del-sur-sinteticos/corridas/salida-breach-check.md`.