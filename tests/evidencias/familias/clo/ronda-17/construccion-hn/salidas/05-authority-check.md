# /criterio-legal:authority-check 

Los términos ya estaban vigentes (versión 1.6, aceptada con la 1.9.1), así que no registré ninguna aceptación. En esta revisión de firmas hay un hallazgo: en CTR-5001, Ingrid Paz firmó por la entidad sin facultad según la matriz.

# Firmas y facultades · Constructora del Valle de Sula Sintética · al 2026-10-06

**Entidad:** Constructora del Valle de Sula Sintética (08010005824631) · **Fecha de corte:** 2026-10-06 · **Procesado:** 2026-10-06 · **Agente:** Fidel, versión 1.9.1 · **Comando:** `authority-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Quien firmó por la entidad no tenía facultad por el tipo o el monto según la matriz de atribuciones (`signed_without_authority`) | CTR-5001: Ingrid Paz firmó por 10,400,000.00 y la matriz de atribuciones no le da facultad para ese tipo y monto | 10,400,000.00 | — | — | `contratos/CTR-5001-software-de-obras-de-sula-sintetica-s-de/10-contrato/contrato.md` · `00-referencia/matriz-atribuciones.csv` fila 2 |

## El resultado

| Contrato | Firmó por la entidad | Monto | Con facultad | Firma de las dos partes |
|---|---|---|---|---|
| CTR-5001 | Ingrid Paz | 10,400,000.00 | no | sí |
| CTR-5002 | Mario Bográn | 5,200,000.00 | sí | sí |
| CTR-5003 | Karla Zelaya | 7,800,000.00 | sí | sí |
| CTR-5004 | Mario Bográn | 3,900,000.00 | sí | sí |
| CTR-5005 | Mario Bográn | 2,600,000.00 | sí | sí |
| CTR-5006 | Karla Zelaya | 6,500,000.00 | sí | sí |

Sin opinión sobre la validez del contrato ni de la firma: se compara con la matriz de atribuciones de la organización.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/matriz-atribuciones.csv`
- `contratos/CTR-5001-software-de-obras-de-sula-sintetica-s-de/10-contrato/contrato.md`

---
La corrida quedó registrada como `2026-10-06-authority-check-1`. El motor la cuenta con 5 hallazgos, aunque el reporte solo muestra uno en «Lo que hay que atender». No averigüé de dónde sale la diferencia.