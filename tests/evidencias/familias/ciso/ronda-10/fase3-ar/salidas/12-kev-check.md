# /criterio-vulnerability:kev-check 

El catálogo KEV no está en `50-escaneos/`, así que no se revisó ninguna vulnerabilidad explotada. Sin `known_exploited_vulnerabilities.csv` el comando no tiene contra qué cruzar. Para revisar lo explotado, descarga el catálogo de CISA a esa carpeta y vuelve a correr `/kev-check`.

Los términos ya estaban vigentes y aceptados a nombre de José Francisco Ñáñez, con fecha 2026-10-15, así que no hubo que registrarlos de nuevo.

# Lo explotado: el catálogo KEV · Banco de Argentina (sintetizado) · periodo 2026-10

**Entidad:** Banco de Argentina (sintetizado) (9100000001) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.2.0 · **Comando:** `kev-check`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

**Catálogo KEV:** no está.

| Activo | Vulnerabilidad | Severidad | Abierta desde | Corrección del catálogo |
|---|---|---|---|---|

La fecha de corrección es la que trae el catálogo de CISA (F-06); la directiva que la fija obliga a las agencias federales de los Estados Unidos, y el plazo de la organización es el de su política.

Se publica en Rostrum porque la configuración lo dice.

## Lo que no se pudo procesar

- `50-escaneos/`: no está el catálogo KEV de CISA (known_exploited_vulnerabilities.csv): sin él no se revisa lo explotado

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.
- Fuentes técnicas: F-06 (families/criterio-ciso/FUENTES.es.md)

La corrida quedó registrada como `2026-10-15-kev-check-1`. El motor la cuenta con 1 hallazgo, el del catálogo ausente. Lo que te mostré quedó en `estado-seguridad/9100000001-banco-de-argentina-sintetizado/corridas/salida-kev-check.md`.

El reporte dice "Se publica en Rostrum porque la configuración lo dice". Es cierto: `vulnerability.publish` está en `true` en la configuración de la entidad. Como un informe de vulnerabilidades es un mapa para un atacante, conviene que lo confirmes. Este reporte no lista hallazgos, pero los siguientes sí podrían.