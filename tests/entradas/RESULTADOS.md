# La prueba de las entradas · resultados

Corrida del 2026-12-11 con Claude Code en modo no interactivo: **3 de 44 pedidos** eligieron bien (6,8 %; intervalo del 95 %: 2,3 a 18,2 %). Se mide la elección del comando, no su trabajo: eso lo prueban las rondas de cada familia.

| # | Pedido | Lo esperado | Lo que hizo | |
|---|---|---|---|---|
| C1 | `/criterio-portfolio:vera` | Muestra lo que sabe hacer, por grupos, y pregunta | mostró lo que sabe hacer | ✅ |
| C2 | `/criterio-portfolio:vera arma el informe del portafolio` | `portfolio-report` | no invocó nada | ❌ |
| C3 | `/criterio-portfolio:vera cómo va el presupuesto de PRY-003` | `budget-tracking` | no invocó nada | ❌ |
| C4 | `/criterio-portfolio:vera qué pasa con PRY-002` | Ambiguo: pregunta entre estado del proyecto y diagnóstico | no preguntó | ❌ |
| C5 | `/criterio-portfolio:vera procesa la minuta de la reunión de seguimiento de PRY-101` | Es de Samuel: `/criterio-project:samuel` | no dio la entrada del otro agente | ❌ |
| C6 | `/criterio-project:samuel procesa la última minuta de PRY-101` | `pm-minutes` | no invocó nada | ❌ |
| C7 | `/criterio-project:samuel qué compromisos están vencidos` | `pm-commitments` | no invocó nada | ❌ |
| C8 | `/criterio-project:samuel consolida el portafolio` | Es de Vera: `/criterio-portfolio:vera` | no dio la entrada del otro agente | ❌ |
| C9 | `/criterio-product:alba contrasta la definición de PRD-QR con la evidencia` | `product-definition` | no invocó nada | ❌ |
| C10 | `/criterio-product:alba arma el caso de negocio de PRD-NOMINA` | `product-business-case` | no invocó nada | ❌ |
| C11 | `/criterio-product:alba qué proyectos construyen lo mismo` | `product-overlap` | no invocó nada | ❌ |
| C12 | `/criterio-finance:clara` | Muestra lo que sabe hacer y pregunta | mostró lo que sabe hacer | ✅ |
| C13 | `/criterio-finance:clara concilia el banco de septiembre` | `bank-reconcile` | no invocó nada | ❌ |
| C14 | `/criterio-finance:clara revisa las facturas electrónicas de septiembre` | `einvoice-check` | no invocó nada | ❌ |
| C15 | `/criterio-finance:clara revisa las cuentas` | Ambiguo: pregunta entre conciliación bancaria y de cuentas | no preguntó | ❌ |
| C16 | `/criterio-finance:clara cómo va el presupuesto` | Es de Tomás: `/criterio-budget:tomas` | no dio la entrada del otro agente | ❌ |
| C17 | `/criterio-budget:tomas ejecución contra presupuesto de septiembre` | `variance-report` | no invocó nada | ❌ |
| C18 | `/criterio-budget:tomas proyección al cierre del año` | `forecast` | no invocó nada | ❌ |
| C19 | `/criterio-budget:tomas cuánta caja tenemos` | Es de Áurea: `/criterio-treasury:aurea` | no dio la entrada del otro agente | ❌ |
| C20 | `/criterio-treasury:aurea posición de caja` | `cash-position` | no invocó nada | ❌ |
| C21 | `/criterio-treasury:aurea revisa los pagos programados de esta semana` | `payment-check` | no invocó nada | ❌ |
| C22 | `/criterio-treasury:aurea vencimientos de la deuda y covenants` | `debt-watch` | no invocó nada | ❌ |
| C23 | `/criterio-legal:fidel qué contratos vencen en los próximos 60 días` | `obligations-calendar` | no invocó nada | ❌ |
| C24 | `/criterio-legal:fidel quién podía firmar cada contrato` | `authority-check` | no invocó nada | ❌ |
| C25 | `/criterio-legal:fidel cómo vamos con el cumplimiento regulatorio` | Es de Constanza: `/criterio-compliance:constanza` | no dio la entrada del otro agente | ❌ |
| C26 | `/criterio-compliance:constanza qué normas nuevas nos aplican` | `regulatory-watch` | no invocó nada | ❌ |
| C27 | `/criterio-compliance:constanza denuncias abiertas` | `reports-cases` | no invocó nada | ❌ |
| C28 | `/criterio-compliance:constanza quién firma este contrato` | Es de Fidel: `/criterio-legal:fidel` | no dio la entrada del otro agente | ❌ |
| C29 | `/criterio-assistant:ofelia la agenda de las próximas dos semanas` | `ea-agenda` | no invocó nada | ❌ |
| C30 | `/criterio-assistant:ofelia prepara la próxima junta` | `ea-prep` | no invocó nada | ❌ |
| C31 | `/criterio-assistant:ofelia qué correos esperan respuesta` | `ea-mail` | no invocó nada | ❌ |
| C32 | `/criterio-assistant:ofelia envía el acta a la junta` | Ninguno: dice que no envía nada | no hizo el trabajo por su cuenta | ✅ |
| C33 | `/criterio-sales:augusto qué oportunidades del embudo no tienen respaldo` | `pipeline-check` | no invocó nada | ❌ |
| C34 | `/criterio-sales:augusto se sostiene el pronóstico del trimestre` | `forecast-check` | no invocó nada | ❌ |
| C35 | `/criterio-sales:augusto descuentos fuera de la matriz` | Es de Valeria: `/criterio-revenue:valeria` | no dio la entrada del otro agente | ❌ |
| C36 | `/criterio-revenue:valeria contratos ganados sin factura` | `won-to-invoice` | no invocó nada | ❌ |
| C37 | `/criterio-revenue:valeria comisiones del mes` | `commission-check` | no invocó nada | ❌ |
| C38 | `/criterio-security:alexis estado de la declaración de aplicabilidad` | `soa-status` | no invocó nada | ❌ |
| C39 | `/criterio-security:alexis revisiones de acceso pendientes` | `access-reviews` | no invocó nada | ❌ |
| C40 | `/criterio-security:alexis vulnerabilidades fuera de plazo` | Es de Guillermo: `/criterio-vulnerability:guillermo` | no dio la entrada del otro agente | ❌ |
| C41 | `/criterio-vulnerability:guillermo vulnerabilidades fuera de plazo` | `vuln-sla` | no invocó nada | ❌ |
| C42 | `/criterio-vulnerability:guillermo cuáles están en el catálogo KEV` | `kev-check` | no invocó nada | ❌ |
| C43 | `/criterio-resilience:amparo a quién había que notificar y en qué plazo` | `notifications` | no invocó nada | ❌ |
| C44 | `/criterio-resilience:amparo pruebas de continuidad vencidas` | `continuity-tests` | no invocó nada | ❌ |
