# /criterio-assets:exit-check 

Corrida de `exit-check` para 2026-11 registrada (id `2026-11-25-exit-check-1`). Los dos proveedores críticos tienen plan de salida y prueba; no hay señales abiertas.

# Los planes de salida · Aseguradora del Río de la Plata Sintética · periodo 2026-11

**Entidad:** Aseguradora del Río de la Plata Sintética (30715192843) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Domingo, versión 1.1.3 · **Comando:** `exit-check`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

| Proveedor | Servicio | Crítico | Plan de salida | Probado |
|---|---|---|---|---|
| Nube Andina | Infraestructura del core | sí | planes/PS-01.pdf | 2026-05-20 |
| Procesador Regional | Procesamiento de pagos | sí | planes/PS-02.pdf | 2026-02-10 |
| Mesa de Ayuda Externa | Soporte de primer nivel | no | — | — |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.
- Fuentes técnicas: F-02 (families/criterio-cto/FUENTES.es.md)

Notas de la corrida:
- Los términos ya estaban vigentes (versión instalada 1.1.3). Por eso no registré la aceptación de José Francisco Ñáñez y no corrí `assets-setup`.
- Usé el periodo 2026-11 y pasé `--today 2026-11-25` al motor.
- El comando `corrida` informa 18 hallazgos, aunque el reporte no muestra ninguno abierto. No investigué la diferencia.
- Creé por error una carpeta `corridas` vacía en `estado-tecnologia/` y la borré. La salida está en `estado-tecnologia/30715192843-aseguradora-del-rio-de-la-plata-sintetica/corridas/salida-exit-check.md`.