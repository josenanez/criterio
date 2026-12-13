# /criterio-vulnerability:unpatchable-check 

Los términos ya estaban vigentes, así que no hizo falta registrar una aceptación nueva. El reporte de 2026-10 no encontró nada abierto en este comando.

# Lo que no tendrá parche · Cooperativa Control Sintética · periodo 2026-10

**Entidad:** Cooperativa Control Sintética (900777888) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.5.0 · **Comando:** `unpatchable-check`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

| Activo | Producto | Versión | Fin de soporte | Fuente |
|---|---|---|---|---|
| ctl-db-01 | Base de Datos Sintética | 19c | 2032-04-30 | https://proveedor-sintetico.test/ciclo-de-vida |
| ctl-ad-01 | Directorio Sintético | 2022 | 2031-10-14 | https://proveedor-sintetico.test/ciclo-de-vida |
| ctl-correo-01 | Correo Sintético | 2019 | 2029-10-09 | https://proveedor-sintetico.test/ciclo-de-vida |

| Activo | Vulnerabilidad | En el catálogo KEV | Evidencia de la mitigación |
|---|---|---|---|
| ctl-web-01 | CVE-2099-11003 | sí | 60-remediacion/mitigacion-web-01.pdf |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.

La salida quedó en `estado-seguridad/900777888-cooperativa-control-sintetica/corridas/salida-unpatchable-check.md`. La corrida quedó registrada como `2026-10-15-unpatchable-check-1`, con 0 hallazgos.