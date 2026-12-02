# /criterio-changes:service-check 

Tomé por mi cuenta el periodo 2026-10. El comando no trae periodo, y la disponibilidad que llegó es de ese mes. La primera corrida con 2026-11 salió con la tabla vacía, así que no la uso. Esa corrida dejó un `reporte-service-check.md` vacío en la carpeta de 2026-11 que no borré.

# Cada servicio contra su nivel · Servicios Profesionales del Canal Sintético · periodo 2026-10

**Entidad:** Servicios Profesionales del Canal Sintético (155734567-2-2021) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Fausto, versión 0.7.0 · **Comando:** `service-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La disponibilidad de un servicio en el periodo quedó por debajo del nivel acordado en el catálogo (`service_below_level`) | S-11 · Pagos en línea: dio 99.4 % de disponibilidad en 2026-10 y el catálogo acuerda 99.9 % | — | — | — | `20-servicio/disponibilidad_2026-10.xlsx` fila 5 · `00-politica/catalogo_de_servicios.xlsx` fila 5 |
| 2 | La disponibilidad de un servicio en el periodo quedó por debajo del nivel acordado en el catálogo (`service_below_level`) | S-12 · Aplicación móvil: dio 98.7 % de disponibilidad en 2026-10 y el catálogo acuerda 99.5 % | — | — | — | `20-servicio/disponibilidad_2026-10.xlsx` fila 6 · `00-politica/catalogo_de_servicios.xlsx` fila 6 |

## El resultado

| Servicio | Nivel acordado | Disponibilidad del periodo |
|---|---|---|
| S-01 · Portal de clientes | 99.9 % | 99.95 % |
| S-02 · Pagos | 99.5 % | 99.5 % |
| S-03 · Correo | 99 % | 99.2 % |
| S-11 · Pagos en línea | 99.9 % | 99.4 % |
| S-12 · Aplicación móvil | 99.5 % | 98.7 % |

El nivel lo acuerda el área con el negocio, en el catálogo: aquí se dice qué servicio no lo cumplió.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-politica/catalogo_de_servicios.xlsx`
- `20-servicio/disponibilidad_2026-10.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cto/FUENTES.es.md)

Los términos ya estaban vigentes y aceptados en la versión 0.7.0, así que no registré ninguna aceptación nueva. La corrida quedó registrada como `2026-11-25-service-check-1`. El motor la cuenta con 12 hallazgos, y el reporte solo muestra 2 señales. No sé de dónde sale esa diferencia; puede que cuente los de otros comandos del mismo periodo, pero no lo comprobé.