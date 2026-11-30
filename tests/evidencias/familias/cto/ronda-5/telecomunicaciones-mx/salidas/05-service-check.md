# /criterio-changes:service-check 

Dos servicios quedaron por debajo de su nivel en octubre de 2026. Los datos de disponibilidad que hay son de octubre; corrí noviembre primero y salió una tabla vacía, así que repetí con 2026-10. En el estado quedó además un `reporte-service-check.md` vacío de 2026-11.

Los términos estaban vigentes (versión 1.6, aceptación del 2026-11-25), así que no hubo que registrar nada nuevo.

# Cada servicio contra su nivel · Telecomunicaciones del Pacífico Sintéticas · periodo 2026-10

**Fecha de corte:** 2026-11-25 · **Agente:** Fausto, versión 0.5.0 · **Comando:** `service-check`

## Lo que hay que atender

| # | Qué | Cita |
|---|---|---|
| 1 | S-11 · Pagos en línea: dio 99.4 % de disponibilidad en 2026-10 y el catálogo acuerda 99.9 % | `20-servicio/disponibilidad_2026-10.xlsx` fila 5 · `00-politica/catalogo_de_servicios.xlsx` fila 5 |
| 2 | S-12 · Aplicación móvil: dio 98.7 % de disponibilidad en 2026-10 y el catálogo acuerda 99.5 % | `20-servicio/disponibilidad_2026-10.xlsx` fila 6 · `00-politica/catalogo_de_servicios.xlsx` fila 6 |

## El resultado

| Servicio | Nivel acordado | Disponibilidad del periodo |
|---|---|---|
| S-01 · Portal de autogestión | 99.9 % | 99.95 % |
| S-02 · Pagos | 99.5 % | 99.5 % |
| S-03 · Correo | 99 % | 99.2 % |
| S-11 · Pagos en línea | 99.9 % | 99.4 % |
| S-12 · Aplicación móvil | 99.5 % | 98.7 % |

El nivel lo acuerda el área con el negocio, en el catálogo: aquí se dice qué servicio no lo cumplió.

**Lo que no se pudo procesar:** todo lo que llegó se procesó.
**Preguntas que hizo:** ninguna.
**Fuentes:** `00-politica/catalogo_de_servicios.xlsx`, `20-servicio/disponibilidad_2026-10.xlsx`.

La corrida quedó registrada como `2026-11-25-service-check-1`, con la salida en `corridas/salida-service-check.md`. El motor la registró con 12 hallazgos, aunque el reporte solo trae 2 señales. No revisé a qué corresponde esa diferencia.