# /criterio-changes:service-check 

Los términos ya estaban vigentes, así que no registré ninguna aceptación. Corrí el reporte de `service-check` del periodo 2026-11 con corte al 2026-11-25. La tabla de servicios salió vacía, y no sé por qué.

# Cada servicio contra su nivel · Clínica Bahía de Panamá Sintética · periodo 2026-11

**Entidad:** Clínica Bahía de Panamá Sintética (155767890-2-2019) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Fausto, versión 0.8.0 · **Comando:** `service-check`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

| Servicio | Nivel acordado | Disponibilidad del periodo |
|---|---|---|

El nivel lo acuerda el área con el negocio, en el catálogo: aquí se dice qué servicio no lo cumplió.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.
- Fuentes técnicas: F-01 (families/criterio-cto/FUENTES.es.md)

**Esto significa que no se comparó ningún servicio contra su nivel.** El reporte no trae ninguna fila ni cita ningún documento. Es probable que falten el catálogo de servicios o la disponibilidad del periodo, o que no tengan las columnas esperadas. Revisé solo la carpeta de estado, no la de entrada. Para ver qué falta, hay que correr `/criterio-changes:changes-scan` o `/criterio-changes:changes-setup`.

La corrida quedó registrada como `2026-11-25-service-check-1`. La salida está en `estado-tecnologia/155767890-2-2019-clinica-bahia-de-panama-sintetica/corridas/salida-service-check.md`. Es una copia del reporte del motor, sin las líneas de arriba.

El registro de la corrida dice `hallazgos: 12`, aunque el reporte no muestra ninguno. No lo investigué.