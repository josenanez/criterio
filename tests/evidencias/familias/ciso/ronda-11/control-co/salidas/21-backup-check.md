# /criterio-resilience:backup-check 

Los términos (versión 1.6) ya estaban vigentes, así que no registré ninguna aceptación nueva. El reporte de respaldos de 2026-10 no encontró sistemas con brecha sobre su RPO, y la corrida quedó registrada con 0 hallazgos.

# Los respaldos · Cooperativa Control Sintética · periodo 2026-10

**Entidad:** Cooperativa Control Sintética (900777888) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.2.1 · **Comando:** `backup-check`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

| Sistema | RPO (horas) | Respaldos exitosos | Mayor brecha (horas) |
|---|---|---|---|
| Core | 24 | 7 | 24.0 |
| Correo | 48 | 4 | 48.0 |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.

La salida está en `estado-seguridad/900777888-cooperativa-control-sintetica/corridas/salida-backup-check.md`. La corrida quedó como `2026-10-15-backup-check-1`.

El comando de corrida habría fallado sin la carpeta `corridas/`. La creé porque no existía.