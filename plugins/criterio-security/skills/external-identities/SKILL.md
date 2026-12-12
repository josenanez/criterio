---
name: external-identities
description: "Las cuentas invitadas y externas, los accesos remotos de terceros, los agentes de IA y quién puede iniciar y aprobar pagos: cada invitado habilitado contra su patrocinador, su vencimiento y su último inicio de sesión, y cada identidad contra las facultades de pago que tiene. Úsalo al revisar la exportación del directorio, el registro de invitados o la matriz de facultades de pago. Invitados, cuentas externas, Entra ID, segregación de funciones. External identities, guest accounts, segregation of duties."
---

# Las identidades de afuera

Cinco tablas en `20-accesos/`, cada una opcional; la que falta no se compara y el reporte lo dice.

| Archivo | Qué es | Columnas |
|---|---|---|
| `usuarios.*` | La exportación de usuarios del directorio, como la escribe *Descargar usuarios* de Microsoft Entra ID (F-12) | userPrincipalName, userType; displayName, accountEnabled y, si la exportación la trae, la fecha del último inicio de sesión interactivo |
| `invitados.*` | El registro de invitados de la organización | cuenta, patrocinador, vence |
| `facultades-pago.*` | Quién tiene qué facultad de pago en cada sistema | identidad, sistema, inicia, aprueba |
| `accesos-remotos.*` | Cada acceso remoto de un tercero a un sistema, incluidos los equipos operativos y conectados | tercero, sistema; tipo, habilitado, aprobado_por, vence |
| `agentes-ia.*` | Los agentes de IA que la organización tiene en uso | agente; dueno, identidad, permisos, registro_actividad, estado |

Un invitado es una fila con `userType` Guest. Una cuenta deshabilitada (`accountEnabled` falso) no se compara. Cuando la exportación trae el último inicio de sesión como la propiedad `signInActivity` entera, el motor saca de ahí la fecha.

| Lo que encuentra | Señal |
|---|---|
| Un invitado habilitado cuyo último inicio de sesión interactivo tiene más de `identity.guest_inactive_days` (90 por omisión), o que nunca inició sesión | `guest_account_inactive` |
| Un invitado habilitado que no está en el registro de invitados, que no tiene patrocinador ahí o cuyo vencimiento pasó | `guest_account_unowned` |
| La misma identidad puede iniciar y aprobar pagos en el mismo sistema | `payment_sod_conflict` |
| Un acceso remoto de un tercero todavía habilitado sin quién lo aprobó, sin vencimiento o pasado su vencimiento | `vendor_remote_access_uncontrolled` |
| Un agente de IA en uso sin dueño, sin identidad propia o sin registro de su actividad | `ai_agent_without_controls` |

Un acceso revocado o un agente retirado no se compara. Un agente de IA actúa con permisos como cualquier cuenta: necesita quién responda por él, una identidad que no sea la de una persona y un registro de lo que hizo.

## Lo que no se hace

No se deshabilita ninguna cuenta, no se quita ningún invitado ni se reasigna ninguna facultad: el motor muestra cada caso con su cita y decide el dueño de la cuenta.
