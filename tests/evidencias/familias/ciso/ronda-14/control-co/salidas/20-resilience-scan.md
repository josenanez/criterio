# /criterio-resilience:resilience-scan 

Los incidentes, las revisiones y las pruebas ya estaban en la ficha y coinciden con los documentos, así que no había nada nuevo que llevar. El motor no encontró señales. Los términos estaban vigentes, así que no hizo falta registrar una aceptación nueva.

El inventario marca el archivo `80-revisiones/INC-CTL-101_revision.md` como fuera de lugar, porque iría en `70-incidentes/`. También marca dos archivos ilegibles (`servidor-web.pem` y el `.zip` del respaldo de correo). Esos dos, igual que `credenciales-vpn.txt`, el motor los excluye y no los abre.

# Qué cambió en la respuesta · Cooperativa Control Sintética · periodo 2026-10

**Entidad:** Cooperativa Control Sintética (900777888) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.5.0 · **Comando:** `resilience-scan`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

**En la ficha:** 1 incidentes, 1 revisiones posteriores y 5 pruebas.

**Excluidos por omisión:** 3 archivos —credenciales, llaves o respaldos— que el motor no abre: `00-referencia/credenciales-vpn.txt`, `10-controles/A.8.24_certificados/servidor-web.pem`, `90-continuidad/respaldo-correo-2026-06-20.zip`.

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.
- Fuentes técnicas: F-04 (families/criterio-ciso/FUENTES.es.md)

La salida quedó en `estado-seguridad/900777888-cooperativa-control-sintetica/corridas/salida-resilience-scan.md` y la corrida quedó registrada como `2026-10-15-resilience-scan-1`.