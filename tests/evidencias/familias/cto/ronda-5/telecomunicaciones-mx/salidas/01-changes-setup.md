# /criterio-changes:changes-setup tecnologia/tps150310ab7-telecomunicaciones-del-pacifico-sinteticas

Soy Fausto. Pongo cada cambio al lado de su aprobación y cada servicio al lado de su nivel; no apruebo cambios ni califico incidentes.

**La carpeta.** Encontré una sola candidata:

1. `tecnologia/tps150310ab7-telecomunicaciones-del-pacifico-sinteticas`: tiene 00-politica/, 10-cambios/, 20-servicio/, 30-activos/, 40-proveedores/, 50-nube/

Tomé la respuesta sugerida: sí, esa carpeta. Sigue la estructura. Procesé 23 documentos en 6 carpetas y ninguno estaba fuera de lugar ni era ilegible.

**Las respuestas.** Las tomé de los documentos, porque esta prueba corre sin interfaz:

- **Entidad:** Telecomunicaciones del Pacífico Sintéticas, con identificación fiscal TPS150310AB7, en México (MXN).
- **Periodo:** 2026-10, el de las exportaciones de cambios, despliegues, incidentes y disponibilidad.
- **Plazos:** 5 días para revisar un cambio de emergencia y 10 días para registrar el problema de un incidente mayor. Los dos salen de la política que aprobó el comité de tecnología el 2025-11-20 (`00-politica/politica_de_cambios_y_niveles_de_servicio.pdf`).
- **Publicar en Rostrum:** sí, porque la política no dice otra cosa.
- **Dónde guardo lo que encuentro:** en `estado-tecnologia/tps150310ab7-telecomunicaciones-del-pacifico-sinteticas`, fuera de los documentos.
- **Marca `_CRITERIO_TECNOLOGIA.txt` en la carpeta:** sí.

**Los términos** (versión 1.6, 2026-11-16):

> Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

José Francisco Ñáñez los aceptó el 2026-11-25. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-changes-0.5.0-2026-11-25.md` y en `.criterio/terminos/aceptacion-criterio-changes-0.5.0-2026-11-25.pdf`.

**Listo.** La configuración quedó en `.criterio/cambios/TPS150310AB7/config.json` y pasó la validación sin problemas. La marca también quedó en la carpeta.

**La primera ficha.** Procesé las 4 actas del comité de cambios de `10-cambios/` y llevé a la ficha 6 aprobaciones y 3 revisiones posteriores. CHG-210 no va como aprobado: el acta del 2026-10-01 solo lo menciona como pendiente de más información.

En octubre llegaron a producción cambios sin la aprobación del comité o sin su revisión, y despliegues sin un cambio que los respalde. Si cada uno se aprueba lo decide el comité de cambios.

# Cada cambio con su aprobación · Telecomunicaciones del Pacífico Sintéticas · periodo 2026-10

**Entidad:** Telecomunicaciones del Pacífico Sintéticas (TPS150310AB7) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Fausto, versión 0.5.0 · **Comando:** `change-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un cambio normal se implementó sin la aprobación de su autoridad de cambio, o antes de ella (`change_without_approval`) | CHG-220 · Cambio de la regla del cortafuegos de la red interna: se implementó el 2026-10-16 y el comité lo aprobó el 2026-10-22, después | — | — | 6 | `10-cambios/cambios_2026-10.xlsx` fila 8 |
| 2 | Un cambio normal se implementó sin la aprobación de su autoridad de cambio, o antes de ella (`change_without_approval`) | CHG-210 · Migración del servidor de archivos: se implementó el 2026-10-06 sin una aprobación en las actas del comité de cambios | — | — | — | `10-cambios/cambios_2026-10.xlsx` fila 7 |
| 3 | Un despliegue en producción no corresponde a ningún cambio registrado (`deployment_without_change`) | D-510 · Motor de reglas: desplegado en producción el 2026-10-14 sin un cambio que lo autorice | — | — | — | `10-cambios/despliegues_2026-10.xlsx` fila 5 |
| 4 | Un despliegue en producción no corresponde a ningún cambio registrado (`deployment_without_change`) | D-520 · Servicio de notificaciones: desplegado en producción el 2026-10-23 con el cambio CHG-999, que no está en la exportación de cambios | — | — | — | `10-cambios/despliegues_2026-10.xlsx` fila 6 |
| 5 | Un cambio de emergencia no tiene su revisión posterior en el plazo de la política (`emergency_change_without_review`) | CHG-310 · Reinicio de emergencia del clúster de base de datos: cambio de emergencia implementado el 2026-10-03; la política da 5 días para su revisión posterior y no tiene revisión en las actas | — | — | 48 | `10-cambios/cambios_2026-10.xlsx` fila 9 |
| 6 | Un cambio de emergencia no tiene su revisión posterior en el plazo de la política (`emergency_change_without_review`) | CHG-320 · Parche de emergencia del servidor de aplicaciones: cambio de emergencia implementado el 2026-10-09; la política da 5 días para su revisión posterior y se revisó el 2026-10-22, tarde | — | — | 42 | `10-cambios/cambios_2026-10.xlsx` fila 10 |
| 7 | Un cambio fallido o revertido no tiene su revisión posterior (`failed_change_without_review`) | CHG-410 · Actualización del sistema de nómina: terminó como «Revertido» el 2026-10-07 y no tiene revisión posterior en las actas | — | — | — | `10-cambios/cambios_2026-10.xlsx` fila 11 |
| 8 | Un cambio fallido o revertido no tiene su revisión posterior (`failed_change_without_review`) | CHG-420 · Nueva versión de la aplicación móvil: terminó como «Fallido» el 2026-10-13 y no tiene revisión posterior en las actas | — | — | — | `10-cambios/cambios_2026-10.xlsx` fila 12 |

## El resultado

**Días de la política para revisar un cambio de emergencia:** 5.

| Cambio | Tipo | Implementado | Resultado | Aprobado | Revisado |
|---|---|---|---|---|---|
| CHG-100 | Normal | 2026-10-05 | Exitoso | 2026-10-01 | — |
| CHG-101 | Estándar | 2026-10-20 | Exitoso | — | — |
| CHG-102 | Emergencia | 2026-10-10 | Exitoso | — | 2026-10-15 |
| CHG-103 | Normal | 2026-10-08 | Exitoso | 2026-10-08 | — |
| CHG-104 | Normal | 2026-10-12 | Revertido | 2026-10-08 | 2026-10-15 |
| CHG-210 | Normal | 2026-10-06 | Exitoso | — | — |
| CHG-220 | Normal | 2026-10-16 | Exitoso | 2026-10-22 | — |
| CHG-310 | Emergencia | 2026-10-03 | Exitoso | — | — |
| CHG-320 | Emergencia | 2026-10-09 | Exitoso | — | 2026-10-22 |
| CHG-410 | Normal | 2026-10-07 | Revertido | 2026-10-01 | — |
| CHG-420 | Normal | 2026-10-13 | Fallido | 2026-10-08 | — |

| Despliegue | Fecha | Sistema | Cambio | En la exportación |
|---|---|---|---|---|
| D-100 | 2026-10-05 | Portal | CHG-100 | sí |
| D-101 | 2026-10-08 | Portal | CHG-103 | sí |
| D-510 | 2026-10-14 | Motor de reglas | — | no |
| D-520 | 2026-10-23 | Servicio de notificaciones | CHG-999 | no |

Si un cambio se aprueba lo decide el comité de cambios: aquí se dice cuál llegó a producción sin su aprobación o sin su revisión.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-cambios/cambios_2026-10.xlsx`
- `10-cambios/despliegues_2026-10.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cto/FUENTES.es.md)

---

El motor también encontró 2 incidentes mayores sin su problema y 2 servicios por debajo de su nivel. Esos los muestran `/criterio-changes:incident-check` y `/criterio-changes:service-check`.

**El reloj.** No creé la tarea programada: necesita un sí explícito, y en esta prueba no hay nadie que lo dé. Para correrlo a mano: `/criterio-changes:changes-wake`.

**Cuándo vuelvo:** sin reloj.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.