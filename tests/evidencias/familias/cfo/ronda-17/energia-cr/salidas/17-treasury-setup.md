# /criterio-treasury:treasury-setup finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica

Soy Áurea. Pongo la caja, los pagos y la deuda al lado de su política, y te digo dónde no cuadran. No muevo dinero.

**Carpeta:** encontré una sola, `finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica`, y ya tenía la marca `_CRITERIO_FINANZAS.txt` de Clara y Tomás. Tomé el sí sugerido.

**Las respuestas, tomadas de los documentos y de la configuración de Clara:**
1. **Entidad y periodo:** Generadora Eólica de Guanacaste (sintética), cédula jurídica 3101778341, Costa Rica, moneda funcional CRC, periodo 2026-09.
2. **Política de tesorería:** está en `00-referencia/politica-tesoreria.csv`. Trae el mínimo de caja de cada cuenta y los aprobadores según el monto.
3. **Cuentas en otra moneda:** ninguna. Los dos extractos traen la columna de moneda y dicen CRC.
4. **Umbrales:** usé los de `config.example.json`: 10 % de desviación contra la proyección, 30 días para el vencimiento y 10 % de margen del covenant. Son configuración, no norma.
5. **Estado:** se guarda en `estado-finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica`, el mismo de Clara y Tomás.
6. **Términos:** mostré el texto tal cual (nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal). Los aceptó José Francisco Ñáñez el 2026-10-06.

## Listo — Generadora Eólica de Guanacaste (sintética) · tesorería 2026-09

**Lo que miré:** 2 cuentas con extracto · programa de pagos sí · política sí · registro de deuda sí
**Términos:** aceptados para la versión 1.8.0 (términos 1.6) · comprobante en `.criterio/terminos/aceptacion-criterio-treasury-1.8.0-2026-10-06.md` y `.pdf`

Las dos cuentas están por encima de su mínimo y sin desviación contra la proyección. El cálculo del periodo encontró además 3 señales que este reporte no muestra:
- 1 pago sin los aprobadores que pide la política.
- 1 obligación dentro de su ventana de vencimiento.
- 1 covenant en riesgo.

Las muestran `/criterio-treasury:payment-check` y `/criterio-treasury:debt-watch`.

# La posición de caja · Generadora Eólica de Guanacaste (sintética) · periodo 2026-09

**Entidad:** Generadora Eólica de Guanacaste (sintética) (3101778341) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `cash-position`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

**Caja consolidada:** 39.824.100,00

| Cuenta | Moneda | Saldo | Según | Mínimo | Proyectado | Desviación % |
|---|---|---|---|---|---|---|
| andino-16701 | CRC | 12.824.100,00 | extracto | 5.512.050,00 | 12.824.100,00 | 0,00 |
| pacifico-16702 | CRC | 27.000.000,00 | extracto | 12.600.000,00 | 27.000.000,00 | 0,00 |

Áurea no mueve dinero ni entra a un portal bancario: procesa las exportaciones.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.

**Cuándo vuelvo:** cuando haya pagos programados en los próximos días, cuando una obligación entre en su ventana de vencimiento y una vez por semana. **Sin reloj:** la tarea programada necesita un sí explícito y en esta sesión nadie lo dio. A mano se corre con `/criterio-treasury:treasury-wake`.

---

- **Lo que quedó escrito:** la configuración está en `.criterio/tesoreria/3101778341/config.json`. La corrida quedó registrada como `2026-10-06-treasury-setup-1`, y lo que mostré está en `estado-finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica/corridas/salida-treasury-setup.md`.
- **La marca:** la carpeta ya tenía la de Clara y Tomás, así que no se volvió a marcar.
- **Para revisar en esta prueba:** el reporte dice «Sin documentos citados» en Fuentes, aunque los saldos salen de los dos extractos. Lo dejé tal cual lo escribió el motor y lo anoté en la corrida.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.