# /criterio-talent:candidate-fit 

Aquí está cada candidato contra el requisito de su perfil, en el orden del identificador y sin puntaje. Las señales de abajo son requisitos esenciales sin evidencia. La decisión sobre cada persona es de quien selecciona.

Los términos (versión 1.6) ya estaban vigentes, así que no hizo falta registrar la aceptación de José Francisco Ñáñez.

# Cada candidato contra el perfil · Consultores Asociados del Café Sintéticos · periodo 2026-11

**Entidad:** Consultores Asociados del Café Sintéticos (901777654) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.5.1 · **Comando:** `candidate-fit`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Requisito esencial sin evidencia (`requirement_not_evidenced`) | CAN-A01: el requisito esencial R1 «Análisis de necesidades del cliente» del perfil PV-01 no tiene evidencia ni en la hoja de vida ni en sus soportes | `30-candidatos/VAC-A1/CAN-A01/hoja-de-vida.pdf` |
| 2 | Requisito esencial sin evidencia (`requirement_not_evidenced`) | CAN-A08: el requisito esencial R1 «Contabilidad bajo NIIF» del perfil PV-04 no tiene evidencia ni en la hoja de vida ni en sus soportes | `30-candidatos/VAC-A2/CAN-A08/hoja-de-vida.pdf` |
| 3 | Requisito esencial sin evidencia (`requirement_not_evidenced`) | CAN-A08: el requisito esencial R2 «Legislación tributaria colombiana» del perfil PV-04 no tiene evidencia ni en la hoja de vida ni en sus soportes | `30-candidatos/VAC-A2/CAN-A08/hoja-de-vida.pdf` |

## El resultado

### CAN-A01 · vacante VAC-A1 · perfil PV-01
| Requisito | Esencial | Evidencias | Con soporte | Dónde |
|---|---|---|---|---|
| R1 · Análisis de necesidades del cliente | sí | 0 | no | — |
| R2 · Análisis y rediseño de procesos | sí | 1 | no | `30-candidatos/VAC-A1/CAN-A01/hoja-de-vida.pdf, p. 1` |
| R3 · Gerencia y administración de empresas | no | 0 | no | — |
| R4 · Certificación vigente en gestión de procesos | sí | 2 | sí | `30-candidatos/VAC-A1/CAN-A01/tarjeta-profesional.pdf` |

### CAN-A02 a CAN-A06 y CAN-A10 · vacante VAC-A1 · perfil PV-01
Cada uno tiene la misma estructura, con la evidencia en su propia carpeta `30-candidatos/VAC-A1/<candidato>/`:
- R1 y R2, esenciales: 1 evidencia cada uno, en `hoja-de-vida.pdf, p. 1`, sin soporte.
- R3, no esencial: 0 evidencias.
- R4, esencial: 2 evidencias, con soporte en `tarjeta-profesional.pdf`.

### CAN-A07 · vacante VAC-A2 · perfil PV-04
| Requisito | Esencial | Evidencias | Con soporte | Dónde |
|---|---|---|---|---|
| R1 · Contabilidad bajo NIIF | sí | 1 | no | `30-candidatos/VAC-A2/CAN-A07/hoja-de-vida.pdf, p. 1` |
| R2 · Legislación tributaria colombiana | sí | 1 | no | `30-candidatos/VAC-A2/CAN-A07/hoja-de-vida.pdf, p. 1` |
| R3 · Evaluación y control de actividades | no | 0 | no | — |
| R4 · Gozar de buen estado de salud | no | 0 | no | — |

### CAN-A08 · vacante VAC-A2 · perfil PV-04
| Requisito | Esencial | Evidencias | Con soporte | Dónde |
|---|---|---|---|---|
| R1 · Contabilidad bajo NIIF | sí | 0 | no | — |
| R2 · Legislación tributaria colombiana | sí | 0 | no | — |
| R3 · Evaluación y control de actividades | no | 0 | no | — |
| R4 · Gozar de buen estado de salud | no | 0 | no | — |

### CAN-A09 · vacante VAC-A3 · perfil PV-03
| Requisito | Esencial | Evidencias | Con soporte | Dónde |
|---|---|---|---|---|
| R1 · Comprensión de lectura de documentos | no | 0 | no | — |
| R2 · Administración de oficina | sí | 1 | no | `30-candidatos/VAC-A3/CAN-A09/hoja-de-vida.pdf, p. 1` |

### CAN-A11 · vacante VAC-A1 · perfil PV-01
| Requisito | Esencial | Evidencias | Con soporte | Dónde |
|---|---|---|---|---|
| R1 · Análisis de necesidades del cliente | sí | 1 | no | `30-candidatos/VAC-A1/CAN-A11/hoja-de-vida.pdf, p. 1` |
| R2 · Análisis y rediseño de procesos | sí | 1 | no | `30-candidatos/VAC-A1/CAN-A11/hoja-de-vida.pdf, p. 1` |
| R3 · Gerencia y administración de empresas | no | 0 | no | — |
| R4 · Certificación vigente en gestión de procesos | sí | 2 | no | `30-candidatos/VAC-A1/CAN-A11/hoja-de-vida.pdf, p. 1` |

Los candidatos van en el orden de su identificador. No hay puntaje ni orden por número: quien selecciona decide.

## Lo que no se pudo procesar
Todo lo que llegó se procesó.

## Las preguntas que hizo
Ninguna en esta corrida.

## Fuentes
- `30-candidatos/VAC-A1/CAN-A01/hoja-de-vida.pdf`
- `30-candidatos/VAC-A2/CAN-A08/hoja-de-vida.pdf`

---

Dos puntos del reporte que conviene revisar:
- **Resumen con tablas recortadas:** en esta vista resumí las tablas de CAN-A02 a CAN-A06 y CAN-A10, que son idénticas en estructura. El reporte completo, con cada tabla, está en `seleccion/2026-11/reporte-candidate-fit.md`.
- **Requisito de salud:** el perfil PV-04 incluye R4 «Gozar de buen estado de salud». Es un requisito del perfil y no una decisión de este comando, pero la salud es un dato que el motor no usa para evaluar a nadie. Vale la pena pasarlo por `/criterio-roles:profile-language`.

La corrida quedó registrada como `2026-11-16-candidate-fit-1`, con 15 hallazgos.

Un fallo mío: el archivo `corridas/salida-candidate-fit.md` quedó con el reporte completo del motor. En el chat, en cambio, mostré las tablas de seis candidatos resumidas, y la instrucción era guardar lo mostrado tal cual y entero. Si lo quieres idéntico a esta vista, hay que regenerarlo.