# /criterio-assets:vendor-check 

La tabla de proveedores de este periodo salió vacía, y el reporte no dice por qué.

# Cada proveedor contra su nivel · Banco Bandeirante Sintético · periodo 2026-11

**Entidad:** Banco Bandeirante Sintético (60123456000110) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Domingo, versión 0.3.0 · **Comando:** `vendor-check`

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

**Lo que hice:**
- **Términos:** estaban vigentes (versión 1.6, aceptada con la 0.3.0), así que no hizo falta registrar una aceptación nueva.
- **Reporte:** el motor lo escribió en `activos/2026-11/reporte-vendor-check.md`, dentro de la carpeta de estado.
- **Corrida:** la registré dos veces. La primera salida tenía una línea mía que decía que el motor no había encontrado niveles de servicio de contratos. El reporte no dice eso, así que la quité y registré de nuevo. Quedan `2026-11-25-vendor-check-1` y `2026-11-25-vendor-check-2`, y vale la que lleva el `-2`.
- **Dato sin explicar:** el motor devolvió `hallazgos: 12` al registrar, y el reporte dice "nada abierto". No sé a qué corresponde esa cifra.

**Para la tabla vacía:** conviene revisar `40-proveedores/` y la ficha del periodo. Falta saber si hay contratos con nivel de servicio cargados y facturas del periodo. `/criterio-assets:assets-scan` los lleva a la ficha.