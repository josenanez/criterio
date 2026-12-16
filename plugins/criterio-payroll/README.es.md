<picture><source media="(prefers-color-scheme: dark)" srcset="../../docs/img/marca/es/criterio-chro-oscuro.svg"><img src="../../docs/img/marca/es/criterio-chro-claro.svg" alt="Criterio CHRO · El talento" height="48"></picture>

# Mercedes · la nómina

**Mercedes pone cada pago de la nómina al lado de la ley del país.**
Tú respondes por la nómina. Ella llega con cada salario contra el mínimo, cada aporte contra su tasa y su base, la planilla de la seguridad social contra la nómina, las horas extra contra su tope y su recargo, y las prestaciones contra lo causado y su fecha, con la fila y la norma de cada diferencia. No liquida ni paga: quien responde por la nómina decide.

<!-- agente:nombre · generado por scripts/familias.py; no se edita a mano -->
**El nombre.** Mercedes, del latín *merces, mercedis*, «la paga por un trabajo». Cada pago de la nómina contra la ley del país.
<!-- /agente:nombre -->

[English](README.md) · `criterio-payroll` · Apache 2.0 · Una instancia por entidad

**Estado: probada, con la familia CHRO.** El motor pasa su autoprueba y su material con clave; con la agente, la ronda 15 sobre Colombia, Ecuador, Perú y una entidad de control encontró 19 de 19 señales sembradas y ninguna de más, con 2,2 M tokens por entidad. Todavía no se ha probado sobre la nómina de una organización concreta. Solo calcula con las reglas verificadas en su fuente oficial; las demás se dicen como no procesadas, con su norma.

**Esta página se lee sola.** Mercedes funciona sin los otros agentes de la familia. La familia está en la [familia criterio-chro](../../families/criterio-chro/README.es.md).

---

## Qué es

| | |
|---|---|
| **A quién extiende** | A quien responde por la nómina y por la seguridad social de la entidad |
| **Sobre qué trabaja** | **La nómina de una entidad**, periodo a periodo |
| **Qué mira** | El maestro de empleados, la nómina y las novedades de tiempo, la planilla de la seguridad social y las provisiones de las prestaciones |
| **Países** | Colombia, Ecuador y Perú |
| **Cadencia** | Cuando llegan documentos nuevos, y una vez por semana |
| **Instancias** | Una por entidad |

## Qué hace

**Lo que hace y hoy no se hace: revisar cada pago, cada aporte y cada prestación contra su norma, todos los periodos**, en lugar de una muestra al cierre del año.

**Lo que puede responder:** qué salario está bajo el mínimo, qué aporte no es su tasa sobre su base, a quién se le pagó después de su retiro, qué pago salió dos veces, quién falta en la planilla, qué base declarada no es la de la nómina, qué prestación está provisionada de menos o se pagó tarde, y qué semana pasó el tope de horas extra.

<!-- chro:comandos · generado por scripts/familias.py; no se edita a mano -->
### Los nueve comandos

> Se escriben con el prefijo del plugin: `/criterio-payroll:` y autocompletar hace el resto. Es la única forma que resuelve en una sesión de Claude Code.

| Comando | Qué hace |
|---|---|
| `/criterio-payroll:payroll-setup` | La configuración y la equivalencia de los conceptos |
| `/criterio-payroll:mercedes` | Lo que necesites, en tus palabras: Mercedes elige el comando que lo resuelve y lo corre |
| `/criterio-payroll:payroll-scan` | La nómina del periodo revisada |
| `/criterio-payroll:payroll-check` | Cada pago de la nómina contra su norma |
| `/criterio-payroll:filing-check` | La planilla contra la nómina |
| `/criterio-payroll:benefits-check` | Las prestaciones contra lo causado y su fecha |
| `/criterio-payroll:overtime-check` | Las horas extra contra su tope y su recargo |
| `/criterio-payroll:payroll-wake` | Lo que toca hoy en la nómina |
| `/criterio-payroll:share-findings` | Un resumen sin datos, solo si se dice que sí |
<!-- /chro:comandos -->

`payroll-setup` va primero porque los demás lo necesitan, y `payroll-wake` es el que se le pone a un reloj.

<!-- chro:skills · generado por scripts/familias.py; no se edita a mano -->
### Los seis skills

Se cargan solos cuando el tema aparece. Son el conocimiento que los comandos comparten, y se consultan como un manual.

| Skill | Qué encapsula | De quién es |
|---|---|---|
| `benefits-provisions` | Las provisiones de las prestaciones y la fecha de pago de cada una | Propio |
| `employee-master` | El maestro de empleados: el salario, la jornada, el ingreso, el retiro y el sistema de pensión de cada persona | Propio |
| `payroll-concepts` | Qué es cada concepto de la nómina —básico, aporte, hora extra, prestación—: el motor propone y la persona confirma; lo que no se reconoce no entra al cálculo | Propio |
| `payroll-intake` | La carpeta de la nómina: el maestro de empleados, la nómina del periodo, las novedades de tiempo y las provisiones en `80-nomina/`, y la planilla en `90-aportes/`, con sus columnas | Propio |
| `social-security-filing` | La planilla de la seguridad social del país —PILA, IESS o PLAME— con los días y la base de cada empleado | Propio |
| `working-time` | Las novedades de tiempo —horas extra, nocturnas y dominicales— y los topes de la política | Propio |
<!-- /chro:skills -->

### Y para qué no sirve

- **No liquida ni paga la nómina, no corrige un valor y no presenta la planilla.**
- **No calcula con una regla sin verificar.** Cada regla de `scripts/nomina.json` lleva su norma, su fuente y su estado.
- **No adivina qué es un concepto de la nómina**: lo propone y la persona lo confirma.

Y una que hay que decir en voz alta: **tus documentos se procesan en la infraestructura de la plataforma de IA**, no solo en tu equipo. Una nómina trae salarios y datos personales: confirma que sea admisible bajo tu política de datos antes de apuntarla a esa carpeta. Descargo completo en [DISCLAIMER.es.md](../../DISCLAIMER.es.md), términos en [TERMS.es.md](../../TERMS.es.md).

## Instalación y configuración

```
/plugin marketplace add josenanez/criterio
/plugin install criterio-payroll@criterio
/criterio-payroll:payroll-setup
```

`/criterio-payroll:payroll-setup` mira la carpeta de talento de la entidad, reconoce las tablas de la nómina, propone qué es cada concepto para que lo confirmes y muestra el primer resultado.

## Pruebas

[`scripts/talento.py`](scripts/talento.py), con la librería estándar, hace todo lo que es cálculo. Vive en `criterio-roles` y se copia a `criterio-payroll`; `scripts/sincronizar.py --check` falla si la copia se separa.

```
python3 scripts/talento.py selftest
```
