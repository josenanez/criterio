# Corporate Rostrum · deployment

Rostrum stops running on one person's computer and becomes a service of the organisation, in its cloud or its own
data centre. This is phase 1 of [intention 0005](../../../docs/intenciones/0005-rostrum-corporativo/intencion.md).
**Criterio runs no server:** the image runs wherever the organisation decides, and the data never leaves it.

## What the image carries

- Rostrum and nothing else. No data: the organisation's goes in the `/datos` volume.
- An unprivileged user (uid 10001) with no shell. The code belongs to root and cannot be changed from inside.
- It runs on a read-only file system with no kernel capabilities.
- `/salud` for the orchestrator: whether it answers, its version and how many agents it sees. It does not say whose it is and shows no figures, because this route usually sits outside access control.
- **It does not open to the network without access control in front.** Until phase 2 (its own Entra ID sign-in), the platform provides access, and the image does not start unless you say which one.

## Build it

From the repository root:

```
docker build -f plugins/criterio-server/despliegue/Dockerfile -t criterio-rostrum:1.9.0 plugins/criterio-server
```

## Try it with the demo

```
docker run --rm -p 127.0.0.1:8787:8787 -e CRITERIO_DEMO=1 -e CRITERIO_ACCESO=proxy-propio criterio-rostrum:1.9.0
```

Open `http://127.0.0.1:8787/avance`.

## The variables

| Variable | What it is | Default |
|---|---|---|
| `CRITERIO_ACCESO` | The access control in front of Rostrum: `azure-easy-auth`, `aws-alb-oidc`, `google-iap` or `proxy-propio`. **Required.** | — |
| `CRITERIO_MAPA` | The agent map inside the volume | `/datos/.criterio/rostrum/config.json` |
| `CRITERIO_PUERTO` | The port | `8787` |
| `CRITERIO_IDIOMA` | `es` or `en` | The map's |
| `CRITERIO_DEMO` | `1` serves the demo the plugin carries | — |

## The `/datos` volume

It is the organisation's working folder: the one holding `.criterio/rostrum/config.json` and each agent's state folder.
- Rostrum writes the requests there (each agent's inbox), so uid 10001 needs write permission.
- Until phase 4, the agents keep running where they run today and write their state to this same shared folder.

| Where | Volume |
|---|---|
| Azure | Azure Files |
| AWS | Amazon EFS |
| Google Cloud | Filestore or mounted Cloud Storage |
| Own server | A disk or a network share |

**One replica only.** State lives in files, and Rostrum does not coordinate writes between copies.

## In the organisation's cloud

**Azure Container Apps, with Easy Auth and Entra ID (recommended).**
- The image goes to the organisation's Azure Container Registry.
- The app is created with HTTPS ingress to port 8787, one replica, and the Azure Files volume mounted at `/datos`.
- Authentication is turned on with the Microsoft (Entra ID) provider and the "redirect to sign-in" action; `/salud` is excluded.
- Variable: `CRITERIO_ACCESO=azure-easy-auth`.

**AWS ECS on Fargate, behind an Application Load Balancer.**
- The HTTPS listener carries an `authenticate-oidc` action against Entra ID.
- The volume is EFS, and the health check points at `/salud`.
- Variable: `CRITERIO_ACCESO=aws-alb-oidc`.

**Google Cloud Run, with Identity-Aware Proxy (IAP).**
- IAP sits in front of the service, and identity can be federated with Entra ID.
- Variable: `CRITERIO_ACCESO=google-iap`.

## In the organisation's data centre

```
CRITERIO_DATOS=/srv/criterio docker compose -f plugins/criterio-server/despliegue/compose.yaml up -d
```

- Rostrum listens only on the server (`127.0.0.1:8787`).
- The organisation's proxy publishes it (F5, NGINX, IIS or whichever it uses), with its HTTPS certificate and corporate sign-in in front.

## Backup and update

- **Backup:** the volume's (an Azure Files, EFS or disk snapshot). The image keeps nothing.
- **Update:** build the new version with its tag and replace the container on the same volume. History is never deleted: it is only appended to.

## What comes next

| Phase | What it adds |
|---|---|
| 2 | Its own Entra ID sign-in and the roles: leadership, area owner, analyst and auditor |
| 3 | The log of who asked, ran, read and decided |
| 4 | The agents running on the server with the organisation's API |
| 5 | SharePoint and OneDrive sources |
| 6 | The CEO's brief with every team |
