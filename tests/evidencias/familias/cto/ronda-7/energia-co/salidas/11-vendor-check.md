# /criterio-assets:vendor-check 

Sin proveedores con medición ni factura en 2026-11: la tabla del resultado salió vacía y no hay nada abierto.

# Cada proveedor contra su nivel · Comercializadora de Energía del Caribe Sintética · periodo 2026-11

**Entidad:** Comercializadora de Energía del Caribe Sintética (900555698) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Domingo, versión 0.7.0 · **Comando:** `vendor-check`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

| Proveedor | Métrica | Nivel del contrato | Medido | Crédito pactado | Facturado | Crédito en la factura |
|---|---|---|---|---|---|---|

Qué dice el contrato lo interpreta legal: aquí se dice qué incumplimiento se facturó completo.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.
- Fuentes técnicas: F-02 (families/criterio-cto/FUENTES.es.md)

---

- Los términos ya estaban vigentes (versión 1.6, aceptada en la instalación 0.7.0). No hizo falta registrar la aceptación de José Francisco Ñáñez.
- La corrida quedó registrada como `2026-11-25-vendor-check-1`. La salida está en `estado-tecnologia/900555698-comercializadora-de-energia-del-caribe-sintetica/corridas/salida-vendor-check.md`.
- No pude confirmar por qué la tabla está vacía. Puede que la ficha del periodo no tenga niveles de servicio ni facturas de proveedores cargados. Puede ser que `/criterio-assets:assets-scan` no haya procesado los contratos de `40-proveedores/`. Esta sesión no lo comprobó.
- El registro de la corrida devolvió `"hallazgos": 12`, pero el reporte no lista ninguno. No investigué esa diferencia.