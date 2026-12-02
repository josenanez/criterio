# /criterio-assets:assets-setup tecnologia/61234567000188-petroleira-do-espirito-santo-sintetica

Domingo quedó instalado sobre **Petroleira do Espírito Santo Sintética (CNPJ 61234567000188)**. El primer reporte encontró dos activos en producción sin soporte de su fabricante y dos activos sin dueño.

**Cómo quedó configurado:**
- **Configuración:** `.criterio/activos/61234567000188/config.json`. El periodo es 2026-10 y el país Brasil (BRL). La entidad la tomé de la configuración de Fausto, que ya estaba instalado sobre esta entidad.
- **Umbrales:** 15 % de licencias pagadas sin uso y 5 % sobre el presupuesto de cada cuenta de la nube, los dos tomados de la política. Lo que encuentre se publica en Rostrum.
- **Estado:** queda en `estado-tecnologia/61234567000188-petroleira-do-espirito-santo-sintetica`.
- **Marca:** la carpeta ya tenía `_CRITERIO_TECNOLOGIA.txt`, así que no volví a ponerla.
- **Términos:** quedan aceptados por José Francisco Ñáñez el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-assets-0.7.0-2026-11-25.md` y `.pdf`.

**La ficha de 2026-10:** procesé las dos actas del comité de arquitectura y los cuatro contratos.
- **Excepciones:** pasaron a la ficha dos, A-101 hasta 2027-03-31 y A-320 hasta 2026-09-30.
- **Niveles de servicio:** pasaron a la ficha cuatro, uno por proveedor.
- **A-103:** el acta solo dice que su sustitución se evaluará, así que no lleva excepción.

El motor encontró 12 señales en total. El reporte de activos muestra 4 de ellas:

# Cada activo con su dueño y su soporte · Petroleira do Espírito Santo Sintética · periodo 2026-10

**Entidad:** Petroleira do Espírito Santo Sintética (61234567000188) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Domingo, versión 0.7.0 · **Comando:** `asset-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un activo en producción pasó la fecha de fin de soporte de su fabricante sin una excepción aprobada vigente (`asset_out_of_support`) | A-310 · Servidor do banco de dados de clientes: corre en producción y su fabricante terminó el soporte el 2025-12-31; no tiene una excepción aprobada | — | — | 329 | `30-activos/inventario_de_ativos.xlsx` fila 8 |
| 2 | Un activo en producción pasó la fecha de fin de soporte de su fabricante sin una excepción aprobada vigente (`asset_out_of_support`) | A-320 · Sistema operacional do servidor de pagamentos: corre en producción y su fabricante terminó el soporte el 2026-06-30; su excepción venció el 2026-09-30 | — | — | 148 | `30-activos/inventario_de_ativos.xlsx` fila 9 |
| 3 | Un activo del inventario no tiene dueño (`asset_without_owner`) | A-210 · Servidor de integração: el inventario no le asigna un dueño | — | — | — | `30-activos/inventario_de_ativos.xlsx` fila 6 |
| 4 | Un activo del inventario no tiene dueño (`asset_without_owner`) | A-220 · Balanceador de carga: el inventario no le asigna un dueño | — | — | — | `30-activos/inventario_de_ativos.xlsx` fila 7 |

## El resultado

| Activo | Dueño | Ambiente | Fin de soporte | Excepción hasta |
|---|---|---|---|---|
| A-100 · Sistema central | Infraestrutura | Produção | 2028-12-31 | — |
| A-101 · Servidor de relatórios | Infraestrutura | Produção | 2026-03-31 | 2027-03-31 |
| A-102 · Servidor do laboratório | Infraestrutura | Testes | 2024-06-30 | — |
| A-103 · Plataforma de e-mail | Infraestrutura | Produção | 2026-12-31 | — |
| A-210 · Servidor de integração | — | Produção | 2029-06-30 | — |
| A-220 · Balanceador de carga | — | Produção | 2029-06-30 | — |
| A-310 · Servidor do banco de dados de clientes | Infraestrutura | Produção | 2025-12-31 | — |
| A-320 · Sistema operacional do servidor de pagamentos | Infraestrutura | Produção | 2026-06-30 | 2026-09-30 |

Si un activo se renueva, se retira o se exceptúa lo decide el comité de arquitectura: aquí se dice cuál corre sin dueño o sin soporte.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-activos/inventario_de_ativos.xlsx`
- Fuentes técnicas: F-02 (families/criterio-cto/FUENTES.es.md)

Las otras 8 señales se ven con los otros comandos: `license-check` para las licencias faltantes y las pagadas sin uso, `vendor-check` para los incumplimientos sin crédito en la factura y `cloud-check` para las cuentas de la nube sobre su presupuesto.

**Cuándo vuelvo:** no hay tarea programada, porque solo se crea con un sí explícito y en esta prueba nadie lo dio. A mano se corre con `/criterio-assets:assets-wake`.

La corrida quedó registrada como `2026-11-25-assets-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.