# Plan · 0001 · Mercedes

**Estado del punto de partida.** Hecho y sin commit: las reglas de CO, EC y PE en `plugins/criterio-roles/scripts/nomina.json` y el motor `mercedes()` en `talento.py`, con sus 11 señales, su autoprueba y las traducciones. Fuente: `claude/nomina-avance.md`.

## Pasos

1. **Plugin `criterio-payroll`.** Lleva:
   - el manifiesto;
   - los comandos `payroll-setup`, `payroll-check`, `filing-check`, `benefits-check`, `overtime-check`, `payroll-scan`, `mercedes`, `payroll-wake` y `share-findings`;
   - los skills de intake, de equivalencia de conceptos y los que alimentan cada señal;
   - `contratos.json`, README (es/en), TERMS, ACCEPTANCE, REGISTRO y los hooks;
   - los scripts, copiados con `sincronizar.py`.
2. **Lugar en la familia.**
   - Los archivos de la familia CHRO: `familia.json`, `carpetas.json` (80-nomina, 90-aportes, 80-nomina (provisiones)), `fuentes.json` y `DISENO`.
   - Las listas de plugins de `sincronizar`, `raiz`, `rastro`, `compartir`, `contratos` y `setup_corto`.
   - El marketplace y el robot.
3. **Pruebas.**
   - Material de CO, EC y PE con defectos sembrados y una entidad de control.
   - Antes de corregir, cada defecto que aparezca entra como caso de autoprueba.
4. **Verificación.** `verificar.py` en verde y la primera ronda en el Mac de José. Con esa ronda se fija la línea base de costo de Mercedes (decisión 0039).
5. **Reglas pendientes.** Se verifican en fuente oficial:
   - Colombia: parafiscales, cesantías e intereses, y vacaciones;
   - Ecuador: décimos y fondos de reserva;
   - Perú: CTS, vacaciones y asignación familiar.
6. **Solicitud de paquetes reales de nómina**, con la realidad completa de la empresa.
7. **Liberación 6.4.0.** Tiene notas de versión y pasa por la revisión de `REVIEW.md` (errores, datos, voz, cifras y eficiencia).

## Archivos que se tocan

| Ruta | Cambio |
|---|---|
| `plugins/criterio-payroll/` | Nuevo |
| `plugins/criterio-roles/scripts/`, `plugins/criterio-talent/scripts/` | `talento.py`, `talento.en.json` y `nomina.json` (ya hechos) |
| `families/criterio-chro/` | `familia.json`, `carpetas.json`, `fuentes.json`, `DISENO*.md` y `eficiencia.json` |
| `scripts/` y `tests/` | Las listas de plugins y el material de `tests/criterio-payroll/` |
| `.claude-plugin/marketplace.json` | Se agrega el plugin |

## Pruebas nuevas

- La autoprueba de `mercedes()` ya existe. Se le agregan casos por país (EC y PE) y uno por cada defecto que aparezca.
- Contratos: cada señal alimentada por un skill (C8).
- Una ronda de 4 entidades: CO, EC, PE y control.

## Costo estimado (tokens)

- **Ronda:** unos 5 M por entidad, unos 20 M en total. Es una estimación por analogía con Cándido, el agente de selección de la misma familia: la suma de su línea base es 5,21 M por entidad (fuente: `families/criterio-chro/eficiencia.json`).
- **Línea base:** la de Mercedes no existe; queda fijada en esta primera ronda.
- **Construcción en la nube:** no tiene medición por paso; se registra el total de la sesión.

## Riesgos y cómo se revierten

- **Reglas sin verificar.** El motor no calcula con ellas: van a lo no procesado, con su norma.
- **Plugin nuevo.** Retirarlo no toca a los demás.
- **Cambios en `talento.py`.** Los cubre la autoprueba. Si algo falla, se revierte el commit; nunca se reescribe la historia publicada.

## Aprobación

Aprobado por José: 15-dic-2026.
