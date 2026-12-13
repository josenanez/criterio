# /criterio-vulnerability:unpatchable-check 

Este es el reporte de `unpatchable-check` de Seguros del Sur Sintéticos para 2026-10.

Los términos (versión 1.6) ya estaban vigentes, así que no registré ninguna aceptación nueva.

# Lo que no tendrá parche · Seguros del Sur Sintéticos · periodo 2026-10

**Entidad:** Seguros del Sur Sintéticos (965123456) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.5.0

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Una vulnerabilidad del catálogo KEV figura mitigada sin evidencia de la mitigación en ese activo (`kev_mitigated_without_evidence`) | seg-fw-borde-01 · CVE-2099-12002 | `60-remediacion/seguimiento.csv` fila 6 · `50-escaneos/known_exploited_vulnerabilities.csv` fila 3 |

## El resultado

Fin de soporte, activo por activo:

| Activo | Producto | Versión | Fin de soporte | Fuente |
|---|---|---|---|---|
| seg-db-01 | Base de Datos Sintética | 19c | 2032-04-30 | https://proveedor-sintetico.test/ciclo-de-vida |
| seg-ad-01 | Directorio Sintético | 2022 | 2031-10-14 | https://proveedor-sintetico.test/ciclo-de-vida |
| seg-correo-01 | Correo Sintético | 2019 | 2029-10-09 | https://proveedor-sintetico.test/ciclo-de-vida |

Mitigaciones de vulnerabilidades del catálogo KEV:

| Activo | Vulnerabilidad | En el catálogo KEV | Evidencia de la mitigación |
|---|---|---|---|
| seg-fw-borde-01 | CVE-2099-12002 | sí | — |
| seg-web-01 | CVE-2099-11003 | sí | 60-remediacion/mitigacion-web-01.pdf |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión, por su nombre es una credencial o una llave.
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión, .pem es una llave, una credencial o un respaldo.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión, .zip es una llave, una credencial o un respaldo.
- `50-escaneos/`: las exportaciones de Microsoft Defender listan vulnerabilidades, no los equipos escaneados. La cobertura del inventario no se calcula sin otra exportación que lo diga.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-escaneos/known_exploited_vulnerabilities.csv`
- `60-remediacion/seguimiento.csv`

La corrida quedó registrada como `2026-10-15-unpatchable-check-1`. El texto íntegro está en `estado-seguridad/965123456-seguros-del-sur-sinteticos/corridas/salida-unpatchable-check.md`.