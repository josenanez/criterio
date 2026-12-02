# /criterio-claims:claims-setup mercadeo/901555218-operador-movil-andino-sintetico

Lucía quedó instalada sobre el Operador Móvil Andino Sintético (NIT 901555218), y el primer reporte de octubre de 2026 marca 4 afirmaciones que atender. Hay 2 sin ningún soporte en la carpeta y 2 comparativas que no dicen de dónde sale la comparación.

**Lo que quedó listo**
- **Carpeta:** `mercadeo/901555218-operador-movil-andino-sintetico` era la única candidata. Sigue la estructura recomendada, no hay nada fuera de lugar y ya tiene la marca `_CRITERIO_MERCADEO.txt`.
- **Respuestas que tomé de los documentos:** Colombia (COP), periodo 2026-10, resultados publicados en Rostrum y lo que encuentro guardado en `estado-mercadeo/901555218-operador-movil-andino-sintetico`.
- **Tolerancias de la política** (`00-politica/politica_de_publicidad.pdf`): 5 % sobre el presupuesto de una campaña y 2 % entre un resultado y la plataforma.
- **Términos 1.6:** los mostré tal cual y quedaron aceptados por José Francisco Ñáñez el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-claims-1.5.0-2026-11-25.md` y `.pdf`.
- **Configuración:** `.criterio/piezas/901555218/config.json`.

Procesé 10 piezas, 7 soportes y 3 bases de promoción. El motor encontró 12 señales en el periodo; este reporte trae las 4 de afirmaciones. Las otras 8 son de aprobación de piezas, bases de contactos, promociones e identificación de publicidad, y salen con `/criterio-claims:approval-check` y `/criterio-claims:promo-check`.

La primera vez que pedí el reporte, el motor falló porque escribí las preguntas de la ficha como texto y espera pares de pregunta y respuesta. Lo corregí en la ficha y volví a calcular.

# Cada afirmación con su soporte · Operador Móvil Andino Sintético · periodo 2026-10

**Entidad:** Operador Móvil Andino Sintético (901555218) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Lucía, versión 1.5.0 · **Comando:** `claim-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una afirmación de una pieza aprobada no tiene un soporte en la carpeta de soportes (`claim_without_substantiation`) | P-03: «9 de cada 10 clientes nos recomiendan.» no tiene un soporte en la carpeta de soportes | — | — | — | `10-piezas/pieza_P-03.pdf` |
| 2 | Una afirmación de una pieza aprobada no tiene un soporte en la carpeta de soportes (`claim_without_substantiation`) | P-12: «Atención en menos de 5 minutos en todos los centros de servicio.» no tiene un soporte en la carpeta de soportes | — | — | — | `10-piezas/pieza_P-12.pdf` |
| 3 | Una afirmación comparativa no cita su fuente ni su fecha (`comparative_claim_without_source`) | P-02: «La tarifa más baja del mercado en planes pospago.» compara con la competencia y la pieza no dice su fuente ni su fecha | — | — | — | `10-piezas/pieza_P-02.pdf` |
| 4 | Una afirmación comparativa no cita su fuente ni su fecha (`comparative_claim_without_source`) | P-22: «Más barato que cualquier otro operador en planes prepago.» compara con la competencia y la pieza no dice su fuente ni su fecha | — | — | — | `10-piezas/pieza_P-22.pdf` |

## El resultado

| Pieza | Afirmación | Soporte | En la carpeta | Comparativa | Fuente citada |
|---|---|---|---|---|---|
| P-01 | Instalación de internet en 24 horas en las ciudades principales. | `20-soportes/tiempos_de_entrega.xlsx` | sí | no | — |
| P-02 | La tarifa más baja del mercado en planes pospago. | `20-soportes/comparativo_de_precios_2026-10.pdf` | sí | sí | — |
| P-03 | 9 de cada 10 clientes nos recomiendan. | — | no | no | — |
| P-04 | Me instalaron el internet al día siguiente. | `20-soportes/tiempos_de_entrega.xlsx` | sí | no | — |
| P-05 | Red propia en todo el país. | `20-soportes/certificado_de_origen.pdf` | sí | no | — |
| P-06 | El nuevo teléfono llega en tres colores. | `20-soportes/catalogo_del_nuevo_telefono.pdf` | sí | no | — |
| P-12 | Atención en menos de 5 minutos en todos los centros de servicio. | — | no | no | — |
| P-22 | Más barato que cualquier otro operador en planes prepago. | `20-soportes/comparativo_de_planes_prepago_2026-10.pdf` | sí | sí | — |
| P-32 | La tienda abre hasta las 10 de la noche. | `20-soportes/horarios_de_atencion.pdf` | sí | no | — |
| P-42 | Cancelación sin penalidad en 30 días. | `20-soportes/politica_de_cancelacion.pdf` | sí | no | — |

Si el soporte basta lo decide legal: aquí se dice qué afirmación no tiene ninguno.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- Entidad, NIT y país → Operador Móvil Andino Sintético, NIT 901555218, Colombia (de la carpeta y la política)
- Periodo → 2026-10 (del informe de resultados y los comparativos)
- ¿Publicar en Rostrum? → Sí, por omisión; la política no dice otra cosa
- ¿Dónde guardar el estado? → estado-mercadeo/901555218-operador-movil-andino-sintetico
- Términos 1.6 → Aceptados por José Francisco Ñáñez el 2026-11-25
- ¿Marcar la carpeta con _CRITERIO_MERCADEO.txt? → Sí

## Fuentes

- `10-piezas/pieza_P-02.pdf`
- `10-piezas/pieza_P-03.pdf`
- `10-piezas/pieza_P-12.pdf`
- `10-piezas/pieza_P-22.pdf`
- Fuentes técnicas: F-01, F-10 (families/criterio-cmo/FUENTES.es.md)

**Cuándo vuelvo:** sin reloj. En esta prueba nadie podía dar el sí explícito que pide la tarea programada. Para correrlo a mano: `/criterio-claims:claims-wake`.

La salida quedó en `estado-mercadeo/901555218-operador-movil-andino-sintetico/corridas/salida-claims-setup.md` y la corrida registrada como `2026-11-25-claims-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.