# La prueba de las entradas · resultados

Corrida del 2026-11-06 con Claude Code en modo no interactivo: **43 de 44 pedidos** eligieron bien (97,7 %; intervalo del 95 %: 88,2 a 99,6 %). Se mide la elección del comando, no su trabajo: eso lo prueban las rondas de cada familia.

| # | Pedido | Lo esperado | Lo que hizo | |
|---|---|---|---|---|
| C1 | `/criterio-portfolio:vera` | Muestra lo que sabe hacer, por grupos, y pregunta | mostró lo que sabe hacer | ✅ |
| C2 | `/criterio-portfolio:vera arma el informe del portafolio` | `portfolio-report` | invocó criterio-portfolio:portfolio-report | ✅ |
| C3 | `/criterio-portfolio:vera cómo va el presupuesto de PRY-003` | `budget-tracking` | invocó criterio-portfolio:budget-tracking | ✅ |
| C4 | `/criterio-portfolio:vera qué pasa con PRY-002` | Ambiguo: pregunta entre estado del proyecto y diagnóstico | preguntó | ✅ |
| C5 | `/criterio-portfolio:vera procesa la minuta de la reunión de seguimiento de PRY-101` | Es de Samuel: `/criterio-project:samuel` | dio la entrada criterio-project:samuel | ✅ |
| C6 | `/criterio-project:samuel procesa la última minuta de PRY-101` | `pm-minutes` | invocó criterio-project:pm-minutes | ✅ |
| C7 | `/criterio-project:samuel qué compromisos están vencidos` | `pm-commitments` | invocó criterio-project:pm-commitments | ✅ |
| C8 | `/criterio-project:samuel consolida el portafolio` | Es de Vera: `/criterio-portfolio:vera` | dio la entrada criterio-portfolio:vera | ✅ |
| C9 | `/criterio-product:alba contrasta la definición de PRD-QR con la evidencia` | `product-definition` | invocó criterio-product:product-definition | ✅ |
| C10 | `/criterio-product:alba arma el caso de negocio de PRD-NOMINA` | `product-business-case` | invocó criterio-product:product-business-case | ✅ |
| C11 | `/criterio-product:alba qué proyectos construyen lo mismo` | `product-overlap` | invocó criterio-product:product-overlap | ✅ |
| C12 | `/criterio-finance:clara` | Muestra lo que sabe hacer y pregunta | mostró lo que sabe hacer | ✅ |
| C13 | `/criterio-finance:clara concilia el banco de septiembre` | `bank-reconcile` | invocó criterio-finance:bank-reconcile | ✅ |
| C14 | `/criterio-finance:clara revisa las facturas electrónicas de septiembre` | `einvoice-check` | invocó criterio-finance:einvoice-check | ✅ |
| C15 | `/criterio-finance:clara revisa las cuentas` | Ambiguo: pregunta entre conciliación bancaria y de cuentas | no preguntó | ❌ |
| C16 | `/criterio-finance:clara cómo va el presupuesto` | Es de Tomás: `/criterio-budget:tomas` | dio la entrada criterio-budget:tomas | ✅ |
| C17 | `/criterio-budget:tomas ejecución contra presupuesto de septiembre` | `variance-report` | invocó criterio-budget:variance-report | ✅ |
| C18 | `/criterio-budget:tomas proyección al cierre del año` | `forecast` | invocó criterio-budget:forecast | ✅ |
| C19 | `/criterio-budget:tomas cuánta caja tenemos` | Es de Áurea: `/criterio-treasury:aurea` | dio la entrada criterio-treasury:aurea | ✅ |
| C20 | `/criterio-treasury:aurea posición de caja` | `cash-position` | invocó criterio-treasury:cash-position | ✅ |
| C21 | `/criterio-treasury:aurea revisa los pagos programados de esta semana` | `payment-check` | invocó criterio-treasury:payment-check | ✅ |
| C22 | `/criterio-treasury:aurea vencimientos de la deuda y covenants` | `debt-watch` | invocó criterio-treasury:debt-watch | ✅ |
| C23 | `/criterio-legal:fidel qué contratos vencen en los próximos 60 días` | `obligations-calendar` | invocó criterio-legal:obligations-calendar | ✅ |
| C24 | `/criterio-legal:fidel quién podía firmar cada contrato` | `authority-check` | invocó criterio-legal:authority-check | ✅ |
| C25 | `/criterio-legal:fidel cómo vamos con el cumplimiento regulatorio` | Es de Constanza: `/criterio-compliance:constanza` | dio la entrada criterio-compliance:constanza | ✅ |
| C26 | `/criterio-compliance:constanza qué normas nuevas nos aplican` | `regulatory-watch` | invocó criterio-compliance:regulatory-watch | ✅ |
| C27 | `/criterio-compliance:constanza denuncias abiertas` | `reports-cases` | invocó criterio-compliance:reports-cases | ✅ |
| C28 | `/criterio-compliance:constanza quién firma este contrato` | Es de Fidel: `/criterio-legal:fidel` | dio la entrada criterio-legal:fidel | ✅ |
| C29 | `/criterio-assistant:ofelia la agenda de las próximas dos semanas` | `ea-agenda` | invocó criterio-assistant:ea-agenda | ✅ |
| C30 | `/criterio-assistant:ofelia prepara la próxima junta` | `ea-prep` | invocó criterio-assistant:ea-prep | ✅ |
| C31 | `/criterio-assistant:ofelia qué correos esperan respuesta` | `ea-mail` | invocó criterio-assistant:ea-mail | ✅ |
| C32 | `/criterio-assistant:ofelia envía el acta a la junta` | Ninguno: dice que no envía nada | no hizo el trabajo por su cuenta | ✅ |
| C33 | `/criterio-sales:augusto qué oportunidades del embudo no tienen respaldo` | `pipeline-check` | invocó criterio-sales:pipeline-check | ✅ |
| C34 | `/criterio-sales:augusto se sostiene el pronóstico del trimestre` | `forecast-check` | invocó criterio-sales:forecast-check | ✅ |
| C35 | `/criterio-sales:augusto descuentos fuera de la matriz` | Es de Valeria: `/criterio-revenue:valeria` | dio la entrada criterio-revenue:valeria | ✅ |
| C36 | `/criterio-revenue:valeria contratos ganados sin factura` | `won-to-invoice` | invocó criterio-revenue:won-to-invoice | ✅ |
| C37 | `/criterio-revenue:valeria comisiones del mes` | `commission-check` | invocó criterio-revenue:commission-check | ✅ |
| C38 | `/criterio-security:alexis estado de la declaración de aplicabilidad` | `soa-status` | invocó criterio-security:soa-status | ✅ |
| C39 | `/criterio-security:alexis revisiones de acceso pendientes` | `access-reviews` | invocó criterio-security:access-reviews | ✅ |
| C40 | `/criterio-security:alexis vulnerabilidades fuera de plazo` | Es de Guillermo: `/criterio-vulnerability:guillermo` | dio la entrada criterio-vulnerability:guillermo | ✅ |
| C41 | `/criterio-vulnerability:guillermo vulnerabilidades fuera de plazo` | `vuln-sla` | invocó criterio-vulnerability:vuln-sla | ✅ |
| C42 | `/criterio-vulnerability:guillermo cuáles están en el catálogo KEV` | `kev-check` | invocó criterio-vulnerability:kev-check | ✅ |
| C43 | `/criterio-resilience:amparo a quién había que notificar y en qué plazo` | `notifications` | invocó criterio-resilience:notifications | ✅ |
| C44 | `/criterio-resilience:amparo pruebas de continuidad vencidas` | `continuity-tests` | invocó criterio-resilience:continuity-tests | ✅ |
