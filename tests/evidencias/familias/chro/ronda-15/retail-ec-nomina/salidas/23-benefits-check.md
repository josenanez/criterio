# /criterio-payroll:benefits-check 

Las tres prestaciones de Ecuador (décimo tercero, décimo cuarto y fondos de reserva) tienen su regla por verificar. El motor no las calculó y no las comparó con las provisiones.

# Las prestaciones · Almacenes del Pacífico (sintéticos) · periodo 2026-11

**Entidad:** Almacenes del Pacífico (sintéticos) (1792345678001) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Mercedes, versión 2.0.2 · **Comando:** `benefits-check`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

- `nomina.json`: decimo_tercero: la regla (Código del Trabajo art. 111) está por verificar en su fuente oficial; no se calcula
- `nomina.json`: decimo_cuarto: la regla (Código del Trabajo art. 113) está por verificar en su fuente oficial; no se calcula
- `nomina.json`: fondos_reserva: la regla (Ley de Seguridad Social) está por verificar en su fuente oficial; no se calcula

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.

---

- **Términos:** ya estaban vigentes (versión 1.6, aceptados en 2.0.2). El motor no mostró nada nuevo que registrar, así que no registré ninguna aceptación a nombre de José Francisco Ñáñez.
- **Periodo:** como no venía uno en el argumento, usé 2026-11, el mes de la fecha de la prueba.
- **Fecha:** pasé `--today 2026-11-16` al motor en cada llamada que la acepta. `terminos` no la acepta, así que ahí no la pasé.
- **Corrida:** quedó registrada como `2026-11-16-benefits-check-1`. La salida está en `estado-talento/1792345678001-almacenes-del-pacifico-sinteticos/corridas/salida-benefits-check.md`.
- **Qué se guardó:** lo que va arriba del encabezado, el reporte y estas notas.
- **Señales de otros comandos:** el motor contó 5 en este periodo: afiliación, salario bajo el mínimo, aporte mal calculado, recargo de horas extra y tope de horas extra. No son de este comando y no se detallan aquí.