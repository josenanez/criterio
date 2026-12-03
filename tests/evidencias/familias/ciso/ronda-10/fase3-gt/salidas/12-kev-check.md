# /criterio-vulnerability:kev-check 

El catálogo KEV de CISA no está en `50-escaneos/`, así que esta corrida no pudo revisar nada. Para revisar lo explotado, descargue `known_exploited_vulnerabilities.csv` desde CISA, déjelo en esa carpeta y vuelva a correr `/kev-check`. El motor no se conecta a internet.

Los términos (v1.6) ya estaban vigentes, así que no los registré de nuevo. No hubo otras preguntas que responder.

# Lo explotado: el catálogo KEV · Banco de Guatemala (sintetizado) · periodo 2026-10

**Entidad:** Banco de Guatemala (sintetizado) (9200000002) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.1.0 · **Comando:** `kev-check`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

**Catálogo KEV:** no está.

| Activo | Vulnerabilidad | Severidad | Abierta desde | Corrección del catálogo |
|---|---|---|---|---|

La fecha de corrección es la que trae el catálogo de CISA (F-06). La directiva que la fija obliga a las agencias federales de los Estados Unidos, y el plazo de la organización es el de su política.

Se publica en Rostrum porque la configuración lo dice.

## Lo que no se pudo procesar

- `50-escaneos/`: no está el catálogo KEV de CISA (known_exploited_vulnerabilities.csv): sin él no se revisa lo explotado

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.
- Fuentes técnicas: F-06 (families/criterio-ciso/FUENTES.es.md)

La salida quedó en `estado-seguridad/9200000002-banco-de-guatemala-sintetizado/corridas/salida-kev-check.md`. La corrida quedó registrada como `2026-10-15-kev-check-1`.

El reporte dice "Se publica en Rostrum porque la configuración lo dice". Yo no publiqué nada.