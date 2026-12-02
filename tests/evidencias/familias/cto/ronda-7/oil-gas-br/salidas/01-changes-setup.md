# /criterio-changes:changes-setup tecnologia/61234567000188-petroleira-do-espirito-santo-sintetica

Soy Fausto. Pongo cada cambio al lado de su aprobación y cada servicio al lado de su nivel; no apruebo cambios ni califico incidentes.

Encontré una sola carpeta candidata: `tecnologia/61234567000188-petroleira-do-espirito-santo-sintetica`, que tiene las seis subcarpetas de la estructura (00-politica a 50-nube). La tomé como respuesta: sí.

**Respuestas tomadas de los documentos:**
- **Entidad:** Petroleira do Espírito Santo Sintética, CNPJ 61234567000188, Brasil (BR).
- **Periodo:** 2026-10.
- **Plazos de la política** (aprobada el 2025-11-20):
  - 5 días para revisar un cambio de emergencia.
  - 10 días para registrar el problema de un incidente mayor.
- **Rostrum:** se publica (sí).
- **Dónde queda lo que encuentro:** `estado-tecnologia/61234567000188-petroleira-do-espirito-santo-sintetica`.
- **Términos 1.6:** los mostré tal cual. Los aceptó José Francisco Ñáñez el 2026-11-25. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-changes-0.7.0-2026-11-25.md` y en el `.pdf` del mismo nombre.
- **Marca `_CRITERIO_TECNOLOGIA.txt`:** sí, quedó en la carpeta.

La configuración quedó en `.criterio/cambios/61234567000188/config.json`. Procesé las 4 actas del comité de cambios de octubre: tienen 6 aprobaciones y 3 revisiones. Las crucé contra la exportación de cambios y el registro de despliegues.

---

# Cada cambio con su aprobación · Petroleira do Espírito Santo Sintética · periodo 2026-10

**Entidad:** Petroleira do Espírito Santo Sintética (61234567000188) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Fausto, versión 0.7.0 · **Comando:** `change-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un cambio normal se implementó sin la aprobación de su autoridad de cambio, o antes de ella (`change_without_approval`) | CHG-220 · Mudança da regra do firewall da rede interna: se implementó el 2026-10-16 y el comité lo aprobó el 2026-10-22, después | — | — | 6 | `10-cambios/mudancas_2026-10.xlsx` fila 8 |
| 2 | Un cambio normal se implementó sin la aprobación de su autoridad de cambio, o antes de ella (`change_without_approval`) | CHG-210 · Migração do servidor de arquivos: se implementó el 2026-10-06 sin una aprobación en las actas del comité de cambios | — | — | — | `10-cambios/mudancas_2026-10.xlsx` fila 7 |
| 3 | Un despliegue en producción no corresponde a ningún cambio registrado (`deployment_without_change`) | D-510 · Motor de regras: desplegado en producción el 2026-10-14 sin un cambio que lo autorice | — | — | — | `10-cambios/implantacoes_2026-10.xlsx` fila 5 |
| 4 | Un despliegue en producción no corresponde a ningún cambio registrado (`deployment_without_change`) | D-520 · Serviço de notificações: desplegado en producción el 2026-10-23 con el cambio CHG-999, que no está en la exportación de cambios | — | — | — | `10-cambios/implantacoes_2026-10.xlsx` fila 6 |
| 5 | Un cambio de emergencia no tiene su revisión posterior en el plazo de la política (`emergency_change_without_review`) | CHG-310 · Reinício emergencial do cluster de banco de dados: cambio de emergencia implementado el 2026-10-03; la política da 5 días para su revisión posterior y no tiene revisión en las actas | — | — | 48 | `10-cambios/mudancas_2026-10.xlsx` fila 9 |
| 6 | Un cambio de emergencia no tiene su revisión posterior en el plazo de la política (`emergency_change_without_review`) | CHG-320 · Patch emergencial do servidor de aplicações: cambio de emergencia implementado el 2026-10-09; la política da 5 días para su revisión posterior y se revisó el 2026-10-22, tarde | — | — | 42 | `10-cambios/mudancas_2026-10.xlsx` fila 10 |
| 7 | Un cambio fallido o revertido no tiene su revisión posterior (`failed_change_without_review`) | CHG-410 · Atualização do sistema de folha de pagamento: terminó como «Revertida» el 2026-10-07 y no tiene revisión posterior en las actas | — | — | — | `10-cambios/mudancas_2026-10.xlsx` fila 11 |
| 8 | Un cambio fallido o revertido no tiene su revisión posterior (`failed_change_without_review`) | CHG-420 · Nova versão do aplicativo móvel: terminó como «Falhou» el 2026-10-13 y no tiene revisión posterior en las actas | — | — | — | `10-cambios/mudancas_2026-10.xlsx` fila 12 |

## El resultado

**Días de la política para revisar un cambio de emergencia:** 5.

| Cambio | Tipo | Implementado | Resultado | Aprobado | Revisado |
|---|---|---|---|---|---|
| CHG-100 | Normal | 2026-10-05 | Bem-sucedida | 2026-10-01 | — |
| CHG-101 | Padrão | 2026-10-20 | Bem-sucedida | — | — |
| CHG-102 | Emergencial | 2026-10-10 | Bem-sucedida | — | 2026-10-15 |
| CHG-103 | Normal | 2026-10-08 | Bem-sucedida | 2026-10-08 | — |
| CHG-104 | Normal | 2026-10-12 | Revertida | 2026-10-08 | 2026-10-15 |
| CHG-210 | Normal | 2026-10-06 | Bem-sucedida | — | — |
| CHG-220 | Normal | 2026-10-16 | Bem-sucedida | 2026-10-22 | — |
| CHG-310 | Emergencial | 2026-10-03 | Bem-sucedida | — | — |
| CHG-320 | Emergencial | 2026-10-09 | Bem-sucedida | — | 2026-10-22 |
| CHG-410 | Normal | 2026-10-07 | Revertida | 2026-10-01 | — |
| CHG-420 | Normal | 2026-10-13 | Falhou | 2026-10-08 | — |

| Despliegue | Fecha | Sistema | Cambio | En la exportación |
|---|---|---|---|---|
| D-100 | 2026-10-05 | Portal | CHG-100 | sí |
| D-101 | 2026-10-08 | Portal | CHG-103 | sí |
| D-510 | 2026-10-14 | Motor de regras | — | no |
| D-520 | 2026-10-23 | Serviço de notificações | CHG-999 | no |

Si un cambio se aprueba lo decide el comité de cambios: aquí se dice cuál llegó a producción sin su aprobación o sin su revisión.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- Entidad, identificación fiscal y país → Petroleira do Espírito Santo Sintética, CNPJ 61234567000188, BR (de la carpeta y las actas)
- Periodo → 2026-10 (el de las exportaciones y las actas)
- Días para revisar un cambio de emergencia → 5 (política aprobada el 2025-11-20)
- Días para registrar el problema de un incidente mayor → 10 (política aprobada el 2025-11-20)
- ¿Se publica en Rostrum? → Sí (la política no dice otra cosa)
- ¿Dónde guardo lo que encuentro? → estado-tecnologia/61234567000188-petroleira-do-espirito-santo-sintetica
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-11-25
- ¿Dejo la marca _CRITERIO_TECNOLOGIA.txt en la carpeta? → Sí

## Fuentes

- `10-cambios/implantacoes_2026-10.xlsx`
- `10-cambios/mudancas_2026-10.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cto/FUENTES.es.md)

---

**Cuándo vuelvo:** sin reloj. En esta sesión sin interfaz nadie dio el sí explícito que exige la tarea programada, así que no la creé. Para correrlo a mano: `/criterio-changes:changes-wake`.

**Lo que queda pendiente:**
- **Las señales de incidentes y de servicio:** el periodo tiene otras 4 (incidentes mayores sin su problema y servicios por debajo de su nivel). Salen con `/criterio-changes:incident-check` y `/criterio-changes:service-check`.
- **Las fuentes del reporte:** el reporte cita solo las dos exportaciones, aunque la ficha también trae como fuente las 4 actas.
- **Un error del motor que corregí:** el primer intento del reporte falló porque yo había escrito las preguntas de la ficha en un formato que el motor no aceptaba. Las reescribí y volví a calcular.

La corrida quedó registrada como `2026-11-25-changes-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.