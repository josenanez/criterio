# Rostrum corporativo · el despliegue

Rostrum deja de correr en el computador de una persona y pasa a un servicio de la organización, en su nube o en su
centro de datos. Es la fase 1 de la [intención 0005](../../../docs/intenciones/0005-rostrum-corporativo/intencion.md).
**Criterio no opera ningún servidor:** la imagen corre donde la organización decide, y los datos no salen de ella.

## Qué trae la imagen

- Rostrum y nada más. No trae datos: los de la organización van en el volumen `/datos`.
- Un usuario sin privilegios (uid 10001), sin shell. El código es de root y no se puede cambiar desde adentro.
- Corre con el sistema de archivos de solo lectura, sin capacidades del kernel.
- `/salud` para el orquestador: dice si responde, su versión y cuántos agentes ve. No dice de quién es ni muestra cifras, porque esta ruta suele quedar fuera del control de acceso.
- **No se abre a la red sin un control de acceso delante.** Hasta la fase 2 (inicio de sesión propio con Entra ID), el acceso lo pone la plataforma, y la imagen no arranca si no se dice cuál es.

## Construirla

Desde la raíz del repositorio:

```
docker build -f plugins/criterio-server/despliegue/Dockerfile -t criterio-rostrum:1.9.0 plugins/criterio-server
```

## Probarla con la demostración

```
docker run --rm -p 127.0.0.1:8787:8787 -e CRITERIO_DEMO=1 -e CRITERIO_ACCESO=proxy-propio criterio-rostrum:1.9.0
```

Abre `http://127.0.0.1:8787/avance`.

## Las variables

| Variable | Qué es | Por defecto |
|---|---|---|
| `CRITERIO_ACCESO` | El control de acceso delante de Rostrum: `azure-easy-auth`, `aws-alb-oidc`, `google-iap` o `proxy-propio`. **Obligatoria.** | — |
| `CRITERIO_MAPA` | El mapa de agentes dentro del volumen | `/datos/.criterio/rostrum/config.json` |
| `CRITERIO_PUERTO` | El puerto | `8787` |
| `CRITERIO_IDIOMA` | `es` o `en` | El del mapa |
| `CRITERIO_DEMO` | `1` sirve la demostración que trae el plugin | — |

## El volumen `/datos`

Es la carpeta de trabajo de la organización: la que tiene `.criterio/rostrum/config.json` y la carpeta de estado de cada agente.
- Rostrum escribe en ella las peticiones (el buzón de cada agente), así que el uid 10001 necesita permiso de escritura.
- Hasta la fase 4, los agentes siguen corriendo donde corren hoy y escriben su estado en esta misma carpeta compartida.

| Dónde | Volumen |
|---|---|
| Azure | Azure Files |
| AWS | Amazon EFS |
| Google Cloud | Filestore o Cloud Storage montado |
| Servidor propio | Un disco o una carpeta de red |

**Una sola réplica.** El estado vive en archivos y Rostrum no coordina escrituras entre copias.

## En la nube de la organización

**Azure Container Apps, con Easy Auth y Entra ID (recomendado).**
- La imagen se sube al Azure Container Registry de la organización.
- La aplicación se crea con ingreso HTTPS al puerto 8787, una réplica y el volumen de Azure Files montado en `/datos`.
- La autenticación se activa con el proveedor Microsoft (Entra ID) y la acción «redirigir al inicio de sesión»; `/salud` queda excluida.
- Variable: `CRITERIO_ACCESO=azure-easy-auth`.

**AWS ECS en Fargate, detrás de un Application Load Balancer.**
- El listener HTTPS lleva una acción `authenticate-oidc` contra Entra ID.
- El volumen es EFS, y el health check apunta a `/salud`.
- Variable: `CRITERIO_ACCESO=aws-alb-oidc`.

**Google Cloud Run, con Identity-Aware Proxy (IAP).**
- IAP va delante del servicio, y la identidad puede federarse con Entra ID.
- Variable: `CRITERIO_ACCESO=google-iap`.

## En el centro de datos de la organización

```
CRITERIO_DATOS=/srv/criterio docker compose -f plugins/criterio-server/despliegue/compose.yaml up -d
```

- Rostrum escucha solo en el servidor (`127.0.0.1:8787`).
- Lo publica el proxy de la organización (F5, NGINX, IIS o el que use), con su certificado HTTPS y su inicio de sesión corporativo delante.

## Respaldo y actualización

- **Respaldo:** es el del volumen (instantánea de Azure Files, de EFS o del disco). La imagen no guarda nada.
- **Actualización:** se construye la versión nueva con su etiqueta y se reemplaza el contenedor sobre el mismo volumen. La historia no se borra: solo se agrega.

## Lo que viene

| Fase | Qué agrega |
|---|---|
| 2 | Inicio de sesión propio con Entra ID y los roles: dirección, responsable de área, analista y auditor |
| 3 | El registro de quién pidió, corrió, leyó y decidió |
| 4 | Los agentes corriendo en el servidor con la API de la organización |
| 5 | Las fuentes de SharePoint y OneDrive |
| 6 | El parte del CEO con todos sus equipos |
