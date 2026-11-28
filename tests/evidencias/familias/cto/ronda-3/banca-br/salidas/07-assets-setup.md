# /criterio-assets:assets-setup tecnologia/60123456000110-banco-bandeirante-sintetico

Domingo quedó instalado sobre Banco Bandeirante Sintético (CNPJ 60123456000110) para el periodo 2026-10. Su configuración está en `.criterio/activos/60123456000110/config.json`. No hizo falta preguntar nada: la entidad, el país y la carpeta de estado salieron del setup de Fausto, y los umbrales (15 % de licencias sin uso, 5 % sobre el presupuesto de la nube) de la política. La aceptación de los términos quedó a nombre de José Francisco Ñáñez con fecha 2026-11-25, y el comprobante está en `.criterio/terminos/aceptacion-criterio-assets-0.3.0-2026-11-25.md` y `.pdf`. La carpeta ya estaba marcada, así que no la volví a marcar.

En la ficha quedaron dos excepciones, A-320 y A-101, y los cuatro niveles de servicio de los contratos. A-103 solo aparece en el acta como reemplazo «a evaluar», así que no cuenta como excepción. El motor encontró 12 señales en total. Este reporte trae solo las de activos; las de licencias, proveedores y nube salen con `license-check`, `vendor-check` y `cloud-check`, que aún no se han corrido.

---

# Cada activo con su dueño y su soporte · Banco Bandeirante Sintético · periodo 2026-10

**Entidad:** Banco Bandeirante Sintético (60123456000110) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Domingo, versión 0.3.0 · **Comando:** `asset-check`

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

---

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta prueba no había quién lo diera. A mano se corre con `/criterio-assets:assets-wake`.

La corrida quedó registrada como `2026-11-25-assets-setup-1`, y lo que se mostró está en `estado-tecnologia/60123456000110-banco-bandeirante-sintetico/corridas/salida-assets-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.