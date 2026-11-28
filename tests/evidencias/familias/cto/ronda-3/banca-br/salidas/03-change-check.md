# /criterio-changes:change-check 

Las actas del comité de cambios no traen ninguna aprobación ni revisión registrada para estos cambios, así que las columnas «Aprobado» y «Revisado» van vacías. Las señales son hechos que deben confirmar el comité de cambios y el área de tecnología. No son una decisión mía.

# Cada cambio con su aprobación · Banco Bandeirante Sintético · periodo 2026-11

**Entidad:** Banco Bandeirante Sintético (60123456000110) · **Fecha de corte:** 2026-11-25 · **Agente:** Fausto, versión 0.3.0 · **Comando:** `change-check`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Cambio normal sin aprobación o implementado antes de ella (`change_without_approval`) | CHG-100 · Atualização do certificado do portal: implementado el 2026-10-05 | — | `mudancas_2026-10.xlsx` fila 2 |
| 2 | ídem | CHG-103 · Ajuste do limite de sessões: 2026-10-08 | — | fila 5 |
| 3 | ídem | CHG-104 · Nova versão do motor de pagamentos: 2026-10-12 | — | fila 6 |
| 4 | ídem | CHG-210 · Migração do servidor de arquivos: 2026-10-06 | — | fila 7 |
| 5 | ídem | CHG-220 · Mudança da regra do firewall da rede interna: 2026-10-16 | — | fila 8 |
| 6 | ídem | CHG-410 · Atualização do sistema de folha de pagamento: 2026-10-07 | — | fila 11 |
| 7 | ídem | CHG-420 · Nova versão do aplicativo móvel: 2026-10-13 | — | fila 12 |
| 8 | Despliegue en producción sin cambio registrado (`deployment_without_change`) | D-510 · Motor de regras: 2026-10-14, sin cambio que lo autorice | — | `implantacoes_2026-10.xlsx` fila 5 |
| 9 | ídem | D-520 · Serviço de notificações: 2026-10-23, con CHG-999, que no está en la exportación de cambios | — | fila 6 |
| 10 | Cambio de emergencia sin revisión posterior en el plazo (`emergency_change_without_review`) | CHG-310 · Reinício emergencial do cluster de banco de dados: 2026-10-03 | 48 | `mudancas_2026-10.xlsx` fila 9 |
| 11 | ídem | CHG-320 · Patch emergencial do servidor de aplicações: 2026-10-09 | 42 | fila 10 |
| 12 | ídem | CHG-102 · Correção da conciliação de pagamentos: 2026-10-10 | 41 | fila 4 |
| 13 | Cambio fallido o revertido sin revisión posterior (`failed_change_without_review`) | CHG-104 · terminó «Revertida» el 2026-10-12 | — | fila 6 |
| 14 | ídem | CHG-410 · terminó «Revertida» el 2026-10-07 | — | fila 11 |
| 15 | ídem | CHG-420 · terminó «Falhou» el 2026-10-13 | — | fila 12 |

La política da 5 días para revisar un cambio de emergencia. CHG-101 es un cambio estándar, ya preaprobado, y no genera señal.

**No se pudo procesar:** nada, todo lo que llegó se procesó. **Preguntas que hizo:** ninguna.

**Fuentes:** `10-cambios/implantacoes_2026-10.xlsx`, `10-cambios/mudancas_2026-10.xlsx`, F-01.

El reporte completo, con las tablas de resultado por cambio y por despliegue, está en `estado-tecnologia/60123456000110-banco-bandeirante-sintetico/cambios/2026-11/reporte-change-check.md`.

La corrida quedó registrada como `2026-11-25-change-check-1`, y la salida está en `estado-tecnologia/60123456000110-banco-bandeirante-sintetico/corridas/salida-change-check.md`. El motor informa 12 hallazgos y yo conté 15 filas en la tabla, así que cuenta cada señal por separado y no por cambio.

Los términos ya estaban vigentes (versión 1.6, aceptada en 0.3.0), así que no hizo falta registrar una aceptación nueva.