# /criterio-vulnerability:kev-check 

Corrida de prueba (2026-10-15): el catálogo KEV no está en `50-escaneos/`, así que no se revisó lo explotado.

# Lo explotado: el catálogo KEV · Banco de Costa Rica (sintetizado) · periodo 2026-10

**Entidad:** Banco de Costa Rica (sintetizado) (9300000003) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.1.0 · **Comando:** `kev-check`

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

---
Dos notas sobre cómo corrí esto:
- Los términos ya estaban vigentes (versión 2.1.0 aceptada), así que no hubo nada que registrar con el nombre de José Francisco Ñáñez.
- La corrida quedó registrada como `2026-10-15-kev-check-1`. Para revisar lo explotado, descargue `known_exploited_vulnerabilities.csv` de CISA y déjelo en `50-escaneos/`.