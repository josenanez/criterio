# /criterio-data-governance:governance-setup datos/76654321-7-telecomunicaciones-del-biobio-sinteticas

Custodia quedó instalada para Telecomunicaciones del Biobío Sintéticas (RUT 76654321-7), periodo 2026-11.

- **Aceptación de términos:** quedó registrada a nombre de José Francisco Ñáñez con fecha 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-data-governance-1.4.0-2026-11-25.md` y `.pdf`.
- **Configuración y marca:** la configuración está en `.criterio/gobierno/76654321-7/config.json`, y la carpeta de datos quedó marcada con `_CRITERIO_DATOS.txt`.
- **Ficha 2026-11:** procesé las dos políticas, la de conservación y el informe a la junta de octubre. Quedaron en la ficha las dos políticas, los cuatro plazos de conservación y los nueve términos del informe. Las demás señales del periodo (políticas, plazos, glosario y registro de bases) aparecen con `/criterio-data-governance:retention-check` y `/criterio-data-governance:glossary-check`.

# Cada conjunto con su dueño · Telecomunicaciones del Biobío Sintéticas · periodo 2026-11

**Entidad:** Telecomunicaciones del Biobío Sintéticas (76654321-7) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Custodia, versión 1.4.0 · **Comando:** `catalog-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-02 · Consumos: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo_datos.xlsx` fila 3 |
| 2 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-12 · Pagos a proveedores: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo_datos.xlsx` fila 7 |
| 3 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-03 · Proveedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo_datos.xlsx` fila 4 |
| 4 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-22 · Contratos con proveedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo_datos.xlsx` fila 8 |

## El resultado

| Conjunto | Dueño | Clasificación | Tipo | Datos personales |
|---|---|---|---|---|
| DS-01 · Suscriptores | Gerencia comercial | Confidencial | Suscriptores | sí |
| DS-02 · Consumos | — | Restringida | Transaccional | no |
| DS-03 · Proveedores | Compras | — | Proveedores | sí |
| DS-04 · Candidatos | Gestión humana | Confidencial | Candidatos | sí |
| DS-05 · Indicadores de gestión | Planeación | Interna | Transaccional | no |
| DS-12 · Pagos a proveedores | — | Interna | Transaccional | no |
| DS-22 · Contratos con proveedores | Compras | — | Proveedores | no |
| DS-32 · Líneas adicionales | Gerencia comercial | Confidencial | Suscriptores | sí |
| DS-42 · Candidatos a prácticas | Gestión humana | Interna | Candidatos | no |

El dueño y la clasificación los asigna el área: aquí se dice cuál falta.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- Periodo que se evalúa → 2026-11

## Fuentes

- `10-catalogo/catalogo_datos.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

---

**Revisión diaria:** te propongo una tarea programada los días hábiles a las 7:00 para que Custodia revise lo que toca. No la creé, porque en esta sesión nadie dio un sí explícito. Para correrla a mano: `/criterio-data-governance:governance-wake`.

**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-11-25-governance-setup-1`, y la salida completa está en `estado-datos/76654321-7-telecomunicaciones-del-biobio-sinteticas/corridas/salida-governance-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.