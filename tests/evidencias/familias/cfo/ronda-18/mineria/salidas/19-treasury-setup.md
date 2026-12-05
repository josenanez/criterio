# /criterio-treasury:treasury-setup finanzas/0990054321001-minera-condor

## Listo: Minera Cóndor · tesorería 2026-09

**Lo que miré:** 2 cuentas con extracto (andino-4101 y pacifico-4102). También hay programa de pagos, política de tesorería, matriz de firmas, registro de deuda y covenants.

**Cómo respondí lo que nadie podía contestar:**
- **Carpeta:** había una sola candidata y la tomé.
- **Entidad, moneda y aprobador:** salen de la configuración de Clara (USD, aprobador Sofía León).
- **Otras monedas:** las dos cuentas son USD, la funcional. `treasury.currencies` queda vacío.
- **Umbrales:** los de `config.example.json`: 10 % de desviación, 30 días de vencimiento y 10 % de margen del covenant.
- **Estado:** `estado-finanzas/0990054321001-minera-condor`, el mismo de Clara.
- **Marca de la carpeta:** no se autorizó, así que no la puse.

**Términos:** José Francisco Ñáñez los aceptó para esta prueba, versión 1.9.0 (términos 1.6), fecha 2026-10-06. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-treasury-1.9.0-2026-10-06.md` y `.pdf`.

**Dónde quedó:** la configuración está en `.criterio/tesoreria/0990054321001/config.json`.

**Caja consolidada: 85,089.00 USD**

| Cuenta | Saldo | Mínimo | Proyectado | Desviación % |
|---|---|---|---|---|
| andino-4101 | 25,089.00 | 10,544.50 | 25,089.00 | 0.00 |
| pacifico-4102 | 60,000.00 | 28,000.00 | 78,000.00 | -23.08 |

pacifico-4102 está 18,000.00 por debajo de su proyección, más que el umbral del 10 %. Sigue sobre su mínimo de 28,000.00. El reporte completo está en `estado-finanzas/0990054321001-minera-condor/tesoreria/2026-09/reporte-cash-position.md`.

El cómputo trajo 4 señales en total. Las otras tres no están en este reporte; las cubren los otros comandos de Áurea:
- un pago sin aprobación (`payment-check`);
- un pago mal aplicado (`collections-check`);
- un covenant en riesgo (`debt-watch`).

**Cuándo vuelvo:** sin reloj, porque no se pidió. Se corre a mano con `/criterio-treasury:treasury-wake`.

La corrida quedó registrada como `2026-10-06-treasury-setup-1`, con la salida en `estado-finanzas/0990054321001-minera-condor/corridas/salida-treasury-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.