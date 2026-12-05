# /criterio-security:security-setup seguridad/901555123-banco-cordillera-sintetico

Soy Alexis. Pongo cada control de la declaración de aplicabilidad al lado de la evidencia de que operó; no acepto riesgos ni declaro cumplido un control.

La instalación quedó lista para Banco Cordillera (sintético), 901555123, periodo 2026-10. Nadie respondía, así que tomé la respuesta sugerida en cada pregunta.

- **Carpeta:** `seguridad/901555123-banco-cordillera-sintetico`, la única candidata.
- **Excluido y sin abrir:**
  - `00-referencia/credenciales-vpn.txt`, que es una credencial por su nombre.
  - `10-controles/A.8.24_certificados/servidor-web.pem`, que es una llave.
  - `90-continuidad/respaldo-correo-2026-06-20.zip`, que es un respaldo.
- **Columnas:** reconocí por su nombre las de la declaración, los sistemas, los terceros y los riesgos, así que `columns` quedó vacío.
- **Fuera de lugar:** los tres `80-revisiones/INC-BCO-101…103_revision.md` irían en `70-incidentes/`. No moví nada.
- **Términos:** versión 1.6, aceptados por José Francisco Ñáñez el 2026-10-15. El comprobante está en `.criterio/terminos/aceptacion-criterio-security-2.3.0-2026-10-15.md` y en el `.pdf` del mismo nombre.
- **Marca `_CRITERIO_SEGURIDAD.txt`:** no la dejé. Sin un sí de la persona no se crea nada en su carpeta.
- **Configuración y estado:** la configuración está en `.criterio/seguridad/901555123/config.json` y el estado en `estado-seguridad/901555123-banco-cordillera-sintetico`.
- **Ficha 2026-10:**
  - Lleva 12 evidencias de controles, 3 revisiones de accesos y 3 evaluaciones de terceros.
  - En `reviewed` dejé el borrador A.8.28, que no está aprobado, y `excepciones.csv`.
- **Señales del motor:** 10, sin problemas de registro.
  - 1 excepción vencida y 1 sin aprobación.
  - 1 control sin evidencia y 1 con evidencia vencida.
  - 2 revisiones de accesos vencidas y 2 evaluaciones de terceros vencidas.
  - 1 aceptación de riesgo vencida.
  - 1 control aplicable sin responsable.

# Los controles contra su evidencia · Banco Cordillera (sintético) · periodo 2026-10

**Entidad:** Banco Cordillera (sintético) (901555123) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.3.0 · **Comando:** `control-evidence`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un control aplicable de la declaración figura implementado y no tiene ninguna evidencia de que operó (`control_without_evidence`) | A.8.15 · Registro de eventos: figura «Implementado» y la ficha no tiene ninguna evidencia de que operó | — | Oficial de cumplimiento | — | `00-referencia/declaracion-aplicabilidad.xlsx` fila 12 |
| 2 | La evidencia más reciente de un control periódico es anterior a su periodicidad (`control_evidence_stale`) | A.5.18 · Derechos de acceso: la evidencia más reciente es del 2026-06-30 y su periodicidad es de 92 días; venció el 2026-09-30 | — | Jefe de infraestructura | 15 | `00-referencia/declaracion-aplicabilidad.xlsx` fila 5 · `10-controles/A.5.18_derechos-de-acceso_2026-06.pdf` |

## El resultado

| Control | Estado | Evidencias | La más reciente | Vence |
|---|---|---|---|---|
| 5.1 · Políticas de seguridad de la información | Implementado | 1 | 2026-02-20 | 2027-02-21 |
| 5.9 · Inventario de información y otros activos | Implementado | 1 | 2026-07-31 | 2027-01-30 |
| 5.15 · Control de acceso | Implementado | 1 | 2026-09-30 | 2026-12-31 |
| 5.18 · Derechos de acceso | Implementado | 1 | 2026-06-30 | 2026-09-30 |
| 5.19 · Seguridad en las relaciones con proveedores | Implementado | 1 | 2026-03-15 | 2027-03-16 |
| 5.24 · Preparación para la gestión de incidentes | Implementado | 1 | 2026-01-30 | 2027-01-31 |
| 5.30 · Preparación de las TIC para la continuidad | Implementado | 1 | 2026-04-10 | 2027-04-11 |
| 8.7 · Protección contra el malware | Implementado | 1 | 2026-09-30 | 2026-10-31 |
| 8.8 · Gestión de las vulnerabilidades técnicas | Implementado | 1 | 2026-09-30 | 2026-10-31 |
| 8.13 · Copias de seguridad de la información | Implementado | 1 | 2026-09-30 | 2026-10-31 |
| 8.15 · Registro de eventos | Implementado | 0 | — | — |
| 8.16 · Actividades de seguimiento | Implementado | 1 | 2026-09-15 | 2026-10-16 |
| 8.24 · Uso de la criptografía | Implementado | 1 | 2026-05-20 | 2027-05-21 |
| 8.28 · Codificación segura | En implementación | 0 | — | — |

Ningún control se declara cumplido aquí: se dice cuál no tiene evidencia de que operó.

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

- ¿Qué carpeta de la entidad se procesa? → seguridad/901555123-banco-cordillera-sintetico (la única candidata)
- ¿Se deja la marca _CRITERIO_SEGURIDAD.txt en la carpeta? → No: no se creó nada en la carpeta de documentos
- ¿Se programa el reloj diario? → No: sin reloj en esta sesión de prueba

## Fuentes

- `00-referencia/declaracion-aplicabilidad.xlsx`
- `10-controles/A.5.18_derechos-de-acceso_2026-06.pdf`

**Cuándo vuelvo:** sin reloj. A mano: `/criterio-security:security-wake`.

La corrida quedó registrada como `2026-10-15-security-setup-1`. La salida completa está en `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-security-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.