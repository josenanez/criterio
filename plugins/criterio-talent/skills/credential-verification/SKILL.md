---
name: credential-verification
description: "Los títulos y tarjetas profesionales verificados en los registros públicos de cada país: lo que no se encontró y los finalistas sin ninguna verificación. Úsalo al revisar verificaciones de títulos antes de una oferta. Credential verification, degree registry, professional license."
---

# La verificación de títulos

`60-evaluacion/verificaciones.*`: una fila por consulta que hizo la organización en un registro público (el de educación superior, el consejo profesional o el registro de talento humano en salud de su país), con candidato, título, registro, resultado y fecha. El agente no consulta registros por su cuenta: procesa la consulta que la organización registró.

| Lo que encuentra | Señal |
|---|---|
| Un título o una tarjeta que el registro no encontró, o que está vencida o suspendida | `credential_not_found` |
| Un candidato finalista, con oferta o contratado sin ningún título verificado | `credential_not_verified` |

Qué registro vale para cada título lo define la organización; las fuentes oficiales de cada país se verifican antes de citarlas.
