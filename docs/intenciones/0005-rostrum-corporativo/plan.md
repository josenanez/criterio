# 0005 · Plan

Por fases. Cada fase se libera sola, con su versión, y deja algo que una organización ya puede usar.

| # | Fase | Qué queda | Prueba | Tokens estimados |
|---|---|---|---|---|
| 1 | **La imagen** | `Dockerfile` y `compose.yaml`; configuración por variables de entorno; los datos en un volumen; `/salud`; HTTPS detrás del proxy de la organización; guía de despliegue en Azure Container Apps, AWS ECS, Cloud Run y en un servidor propio; respaldo y actualización | la imagen arranca limpia y sirve la demostración; selftest dentro del contenedor | ~1,5 M |
| 2 | **Identidad con Entra ID** | entrada por OIDC (código con PKCE); sesión firmada; roles desde los grupos de Entra (dirección, responsable de área, analista, auditor); cada petición firmada con la persona | selftest con un proveedor OIDC de prueba local; sin sesión, nada se ve | ~2 M |
| 3 | **El registro** | quién pidió, quién corrió, qué salió, quién leyó y quién decidió; solo se agrega, encadenado por hash; vista `/registro` para el auditor | selftest: alterar una línea rompe la cadena | ~0,8 M |
| 4 | **Los agentes en el servidor** | corridas programadas y a pedido con la clave de la organización (Agent SDK o `claude -p`); tope por área y por mes con aviso; el costo de cada corrida en `/consumo` | una corrida programada se hace sola y queda en el registro con su costo | ~2,5 M |
| 5 | **Las fuentes de la organización** | lectura de SharePoint y OneDrive por Microsoft Graph, solo lectura, con la misma aplicación de Entra; una carpeta de red como alternativa | selftest con un Graph simulado; ningún permiso de escritura | ~2 M |
| 6 | **El parte del CEO** | una fila por área con el parte de 0004; pedirle algo a un área desde el celular; el área lo ve firmado | selftest con tres áreas; auditoría de accesibilidad en 390 y 320 px | ~1 M |
| 7 | **Documentación y versión** | README en español e inglés, página del portal, auditoría, idioma y verificación completa; Rostrum 2.0.0 | `verificar.py`, `npm run auditar`, `idioma_rostrum.py` | ~0,8 M |

Total estimado: unos 10,6 M tokens, en siete entregas. No corre ninguna ronda con agentes hasta la fase 4.
