---
name: aml-due-diligence
description: "La debida diligencia de clientes, proveedores y empleados (SARLAFT y sus equivalentes): la actualización de cada tercero según su riesgo, la consulta en listas restrictivas, la aprobación de las personas expuestas políticamente y las alertas sin gestión. Úsalo al revisar el conocimiento del cliente o del proveedor, o al configurar los plazos. KYC, AML, sanctions screening, PEP."
---

# La debida diligencia

En `50-diligencia/`, a nivel de la entidad:

| Archivo | Qué es | Columnas |
|---|---|---|
| `terceros.*` | Cada cliente, proveedor o empleado con su conocimiento | tercero, riesgo; nombre, tipo, actualizacion, consulta_listas, pep, aprobado_pep |
| `alertas.*` | Las alertas de operaciones inusuales | id, fecha; tercero, estado, gestion |

Los plazos los fija la organización con la norma de su país (en Colombia, el SARLAFT de su supervisor), en `due_diligence` de la configuración:

| Clave | Qué es |
|---|---|
| `update_months` | Cada cuántos meses se actualiza un tercero, por riesgo: `{"alto": 12, "medio": 24, "bajo": 36}` |
| `screening_days` | Cada cuántos días se consulta a cada tercero en las listas restrictivas |
| `alert_days` | En cuántos días se gestiona una alerta |

| Lo que encuentra | Señal |
|---|---|
| Un tercero sin actualizar en el plazo de su riesgo | `kyc_update_overdue` |
| Un tercero sin consulta en listas, o con la última más vieja que el plazo | `screening_overdue` |
| Una persona expuesta políticamente sin la aprobación que pide la política | `pep_without_approval` |
| Una alerta abierta más días que el plazo y sin gestión registrada | `aml_alert_unattended` |

Sin los plazos en la configuración, no se compara y el reporte lo dice.

## Lo que no se hace

No se consulta ninguna lista, no se califica el riesgo de un tercero y no se decide si una operación es sospechosa ni si se reporta: Constanza muestra lo que falta con su cita y la persona decide.
