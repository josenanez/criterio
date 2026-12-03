# /criterio-vulnerability:kev-check 

El catálogo KEV de CISA no está en `50-escaneos/`, así que no pude revisar qué vulnerabilidades explotadas siguen abiertas. El reporte sale vacío por esa razón. No quiere decir que no haya nada abierto.

Para revisar lo explotado hace falta descargar `known_exploited_vulnerabilities.csv` y dejarlo en `50-escaneos/`. El motor nunca se conecta a internet, así que tiene que hacerlo la organización. Después se vuelve a correr `/kev-check`.

Los términos (versión 1.6) estaban vigentes con la aceptación ya registrada para la versión instalada 2.1.0, así que no hizo falta volver a registrarlos.

Estas son las demás cifras y fechas del reporte, tal como las dio el motor:

- **Entidad:** Banco de Honduras (sintetizado), 9500000005, periodo 2026-10.
- **Fecha de corte:** 2026-09-30.
- **Fecha de procesamiento:** 2026-10-15.

El reporte dice que se publica en Rostrum porque la configuración lo indica. Yo no publiqué nada.

El reporte está en `<estado>/vulnerabilidades/2026-10/reporte-kev-check.md`. Guardé lo que te mostré, sin cambios, en `estado-seguridad/9500000005-banco-de-honduras-sintetizado/corridas/salida-kev-check.md`. La corrida quedó registrada como `2026-10-15-kev-check-1` y el motor contó 1 hallazgo.