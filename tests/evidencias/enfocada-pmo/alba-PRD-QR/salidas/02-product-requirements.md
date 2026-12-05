## Registro — Pagos QR (PRD-QR) · al 2026-11-20

Los términos 1.6 ya estaban aceptados por José Francisco Ñáñez el 2026-11-20. No hizo falta registrar nada nuevo.

El registro tiene 4 requerimientos y 3 están decididos. El 66,7 % de lo decidido tiene evidencia. El 66,7 % tiene un proyecto nombrado, pero ninguno está confirmado por ficha: no existen las fichas de PRY-101 ni PRY-105.

**Se va a construir y nadie lo pidió**
- **REQ-002**, Cobro recurrente para comercios de suscripción: está aceptado (2026-10-08) y no tiene ninguna evidencia de quien lo pidió. Marcela Ruiz es la doliente.

**Decidido y nadie lo está construyendo**
- **REQ-002** no tiene proyecto.
- **REQ-001** dice PRY-101, pero no hay ficha que lo confirme. Además se aceptó sin plan.
- **REQ-003** dice PRY-105, y tampoco hay ficha.

**Sin doliente, o con un área en vez de una persona**
- **REQ-003**: el doliente es el «Área de Operaciones».
- **REQ-004**: no tiene doliente.

**Sin criterio de aceptación** (solo los decididos)
- REQ-002 y REQ-003.

**Decidido sin documento que lo respalde**
- Ninguno señalado por el motor.

**Lleva meses y nadie lo decide**
- **REQ-004**, Devoluciones parciales por el mismo QR: lleva 202 días propuesto, y el umbral es de 60. Quien tiene la facultad de decidir es el Comité de producto. Su supuesto de que el comercio acepta devolver por el mismo canal nunca se preguntó.

**Evidencia vieja**
- **REQ-003**: lo más nuevo que lo sostiene es el ticket 4471 (Operaciones, Andrés Peña) del 2025-06-10, con 17 meses y sin movimiento.

**Otros vacíos**
- **REQ-001**: la intención (2026-09-12) cambió después de la especificación (2026-09-10). Cierra este vacío Marcela Ruiz.
- **Supuesto sin verificar:** «el comercio tiene conexión de datos al pagar» (REQ-001) lleva 261 días sin verificarse.
- **Definición contra medición:** las transacciones mensuales declaradas son 250.000 y las medidas el 2026-09-01 son 180.000, una brecha del 28 % (umbral 20 %). Los comercios activos están dentro del umbral (1.200 contra 1.150). Las llamadas mensuales no tienen medición.

**Por estado:** 1 propuesto y 3 aceptados. No hay en construcción, entregados ni descartados.

REQ-004 figura con fecha de decisión 2026-10-08 aunque su estado es propuesto. Conviene revisar ese dato en el registro.

El siguiente paso es `/product-trace` para lo decidido que nadie construye. REQ-001 es el único con evidencia y criterios, pero no pasa a `/product-charter` mientras no tenga plan ni ficha de proyecto.

La corrida quedó registrada como `2026-11-20-product-requirements-1`: 16 hallazgos en 13 segundos. La salida completa está en `estado-producto/PRD-QR/corridas/salida-product-requirements.md`.