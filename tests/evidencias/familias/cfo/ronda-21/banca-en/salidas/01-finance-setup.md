# /criterio-finance:finance-setup finanzas/900123456-banco-andino

## Ready — Banco Andino

**What I looked at:** 76 files, periods 2026-01 to 2026-09 and the 2026 budget. Nothing is outside the recommended structure.

**Terms:** José Francisco Ñáñez accepted version 1.6 (family 2.2.0) on 2026-10-06. The receipts are in `.criterio/terminos/aceptacion-criterio-finance-2.2.0-2026-10-06.md` and `.pdf`.

**What I took by default** (nobody could answer):
- **Folder and period:** the only candidate folder, and 2026-09, the latest period with `10-contabilidad/`.
- **Accounts:**
  - **Invoice matching:** sales 4135, purchases 5135/5145/5195 and VAT 2408, all from the engine's `cuentas` call.
  - **Subledger reconciliation:** 1305 and 2205, which have subledgers in both August and September.
  - **Suspense:** 2905, from the September subledger `2905-por-aplicar`.
  - **Banks:** andino-1101 and pacifico-1102.
- **Entity, framework and approver:** Colombia, COP, IFRS group 1. The approver is "Contralor", the default.
- **Checklist:** the organization's own, `00-referencia/checklist-cierre.xlsx`, set as approved.
- **Report language:** English.
- **Mark file:** I did not leave `_CRITERIO_FINANZAS.txt`, because no one answered that question.
- **Clock:** I did not create the scheduled task, for the same reason. To run it by hand, use `/criterio-finance:finance-wake`.

**Close status, period 2026-09**

Sofía León declared the close "en curso" on 2026-10-05. Progress with evidence is 42,31 %, against 53,85 % declared.

There is one signal. C-02 (Conciliar cada cuenta bancaria, owner Andrés Paz) is marked done, but nothing in `2026-09/40-soportes/` supports it.

C-02 blocks the critical path: C-02 → C-07 → C-08 → C-09. Tasks C-01, C-03, C-04 and C-05 are done with support, and C-06 is on time.

**What would improve this:**
- A support document for C-02, such as a signed bank reconciliation.
- Bank reconciliations for the two accounts.
- Confirmation of who approves the close. I used the default.

The full report is at `estado-finanzas/900123456-banco-andino/cierre/2026-09/reporte-close-status.md`. The run is recorded as `2026-10-06-finance-setup-1`.

If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio: that is how others who need it find it.