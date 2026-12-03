# /criterio-vulnerability:kev-check 

No pude revisar lo explotado: el catálogo KEV de CISA (`known_exploited_vulnerabilities.csv`) no está en `50-escaneos/`. Sin él el motor no cruza ningún CVE, así que el resultado sale vacío. Eso no prueba que no haya vulnerabilidades explotadas. Para revisarlas, descargue el catálogo de CISA, déjelo en `50-escaneos/` y vuelva a correr `/kev-check`. El motor no se conecta a internet.

**Términos:** estaban vigentes (versión 1.6, aceptados con la versión 2.1.0 del plugin), así que no hizo falta registrar de nuevo la aceptación de José Francisco Ñáñez.

---

# Lo explotado: el catálogo KEV · Banco de Paraguay (sintetizado) · periodo 2026-10

**Entidad:** Banco de Paraguay (sintetizado) (9400000004) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.1.0 · **Comando:** `kev-check`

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

La corrida quedó registrada como `2026-10-15-kev-check-1`. Guardé lo mostrado en `estado-seguridad/9400000004-banco-de-paraguay-sintetizado/corridas/salida-kev-check.md`.