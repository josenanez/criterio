# /criterio-changes:service-check 

Corrí `service-check` sobre el periodo **2026-10**. Es el de la configuración y el de `disponibilidad_2026-10.xlsx`. Mi primer intento con 2026-11 salió con la tabla vacía porque no hay datos de ese mes. Ese reporte vacío quedó guardado en `cambios/2026-11/reporte-service-check.md`; el válido es el de 2026-10.

Los términos (versión 1.6) ya estaban vigentes, aceptados por José Francisco Ñáñez el 2026-11-25, así que no hubo que pedir `/criterio-changes:changes-setup`.

# Cada servicio contra su nivel · Tiendas del Rímac Sintéticas · periodo 2026-10

**Entidad:** Tiendas del Rímac Sintéticas (20609876541) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Fausto, versión 0.4.0 · **Comando:** `service-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La disponibilidad de un servicio en el periodo quedó por debajo del nivel acordado en el catálogo (`service_below_level`) | S-11 · Pagos en línea: dio 99.4 % de disponibilidad en 2026-10 y el catálogo acuerda 99.9 % | — | — | — | `20-servicio/disponibilidad_2026-10.xlsx` fila 5 · `00-politica/catalogo_de_servicios.xlsx` fila 5 |
| 2 | La disponibilidad de un servicio en el periodo quedó por debajo del nivel acordado en el catálogo (`service_below_level`) | S-12 · Aplicación móvil: dio 98.7 % de disponibilidad en 2026-10 y el catálogo acuerda 99.5 % | — | — | — | `20-servicio/disponibilidad_2026-10.xlsx` fila 6 · `00-politica/catalogo_de_servicios.xlsx` fila 6 |

## El resultado

| Servicio | Nivel acordado | Disponibilidad del periodo |
|---|---|---|
| S-01 · Tienda en línea | 99.9 % | 99.95 % |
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

La corrida quedó registrada como `2026-11-25-service-check-1`. Lo que te mostré está en `corridas/salida-service-check.md`. El motor informó **12 hallazgos** en el registro de la corrida, y este reporte solo muestra 2. No lo verifiqué. Puede ser que cuente señales de otros comandos, pero no puedo confirmarlo.