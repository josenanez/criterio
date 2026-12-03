# /criterio-vulnerability:vuln-setup seguridad/15577890122017-constructora-del-istmo-sintetica

Me detuve en el paso 2: el motor no procesa las exportaciones del escáner, así que Guillermo no quedó listo.

Soy Guillermo. Pongo cada vulnerabilidad del escáner al lado del plazo para corregirla; no corro escaneos ni apruebo excepciones.

**Carpeta:** 1. `seguridad/15577890122017-constructora-del-istmo-sintetica`. Ya estaba marcada con `_CRITERIO_SEGURIDAD.txt` (Constructora del Istmo Sintética, 15577890122017) y tiene las diez carpetas de la estructura. Es la única candidata, así que la tomé.

**No abro:** `00-referencia/credenciales-vpn.txt` (es una credencial, por su nombre), `10-controles/A.8.24_certificados/servidor-web.pem` (es una llave) y `90-continuidad/respaldo-correo-2026-06-20.zip` (es un respaldo).
**Sugerencia:** según el motor, las tres revisiones de `80-revisiones/` (INC-CIS-101, 102 y 103) irían en `70-incidentes/`. No moví nada.

**Respuestas que tomé de los documentos:**
- **Entidad:** Constructora del Istmo Sintética, 15577890122017, Panamá. Son los mismos datos del setup de Alexis.
- **Periodo:** 2026-10.
- **Plazos de corrección:** crítica 15, alta 30, media 90 y baja 180 días calendario, contados desde la primera detección. Salen de la sección 4 de `politica-gestion-vulnerabilidades.pdf`.
- **Ventana de escaneo:** 30 días. Sale de la sección 5 de la misma política, que pide escanear «al menos una vez al mes».
- **Publicación en Rostrum:** no, como viene por omisión.
- **Estado:** `estado-seguridad/15577890122017-constructora-del-istmo-sintetica`.

**Por qué me detuve:**
- **Las tres exportaciones del escáner** (`escaneo-2026-08-20.json.gz`, `escaneo-2026-09-20.json.gz` y `escaneo-2026-10-10.json.gz`): `escaneo` responde «una tabla llega en .csv, .xlsx o un PDF con texto, no en .gz». La guía scanner-exports dice que los `.json.gz` de Microsoft Defender sí se procesan, pero este motor no lo hace. No los descomprimí ni los convertí, porque eso sería crear archivos en los documentos de la organización.
- **`known_exploited_vulnerabilities.csv`:** el motor reconoció la columna `cveID` y pidió una columna de activo. Es el catálogo KEV, no una exportación de escaneo, así que esa pregunta no le aplica.

**Lo que no hice:** sin exportaciones que se puedan procesar no hay ficha del periodo, así que no corrí `dejar-listo`, `compute` ni `reporte`. Por eso tampoco registré la aceptación de los términos a nombre de José Francisco Ñáñez: no hay comprobante.

**Lo que quedó:**
- Un borrador de la configuración en `.criterio/vulnerabilidades/15577890122017/config.json`. `config` todavía no lo validó.
- Lo que muestro aquí, guardado en `estado-seguridad/15577890122017-constructora-del-istmo-sintetica/corridas/salida-vuln-setup.md`.
- La corrida, registrada como `2026-10-15-vuln-setup-1`.

**Para seguir:** la organización tiene que dejar las exportaciones en CSV o Excel, o tiene que haber una versión del motor que procese `.json.gz`. Después se vuelve a correr `/criterio-vulnerability:vuln-setup`.

**Cuándo vuelvo:** sin reloj.