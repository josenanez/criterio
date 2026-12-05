# /criterio-audit-work:sample-check 

Los términos de la versión 1.6.0 ya estaban vigentes (aceptados el 2026-11-24), así que no hizo falta registrarlos de nuevo. El reporte ya corrió y la corrida quedó registrada.

# El muestreo · Cooperativa Control Sintética · periodo 2026-11

**Entidad:** Cooperativa Control Sintética (20602888432) · **Fecha de corte:** 2026-11-24 · **Agente:** Justo, versión 1.6.0 · **Comando:** `sample-check`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

| Trabajo | Prueba | Método | Tamaño | Semilla | Población | Se reproduce |
|---|---|---|---|---|---|---|
| AT-2026-07 | Pagos a proveedores | aleatorio | 30 | 20261101 | 400 | sí |
| AT-2026-07 | Contratos de alto valor | juicio | 25 | — | — | — |

La muestra aleatoria se reproduce así: los identificadores de la población ordenados y `random.Random(semilla).sample` con el tamaño registrado.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.

La salida quedó guardada en `estado-auditoria/20602888432-cooperativa-control-sintetica/corridas/salida-sample-check.md`. El motor registró la corrida como `2026-11-24-sample-check-1`, con 0 hallazgos.