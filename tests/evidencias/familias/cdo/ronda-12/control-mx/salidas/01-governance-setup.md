# /criterio-data-governance:governance-setup datos/rcc200101cd2-retail-control-de-datos-sintetico

Custodia quedó instalada sobre Retail Control de Datos Sintético (`rcc200101cd2`, MX) y la primera ficha del periodo 2026-11 está hecha. No hay nada abierto: los cinco conjuntos tienen dueño y clasificación.

- **Configuración y términos:** la configuración quedó en `.criterio/gobierno/rcc200101cd2/config.json`. José Francisco Ñáñez aceptó los términos 1.6 el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-data-governance-1.8.0-2026-11-25.md` y `.pdf`.
- **Respuestas tomadas de los documentos:**
  - País MX y tolerancia 0.5 %.
  - Publicar en Rostrum: sí.
  - Estado en `estado-datos/rcc200101cd2-retail-control-de-datos-sintetico`.
  - Sin marca `_CRITERIO_DATOS.txt` en la carpeta.
- **Ficha:**
  - Dos políticas: la de datos, con revisión el 2026-12-15, y la de conservación, con revisión el 2027-09-01.
  - Cuatro plazos de conservación: Clientes 120 meses, Transaccional 120, Candidatos 24 y Proveedores 60.
  - Cuatro términos del informe de junta, y los cuatro están en el glosario.
- **Resultado:** `compute` y `catalog-check` no dieron señales. El reporte está en `estado-datos/rcc200101cd2-retail-control-de-datos-sintetico/gobierno/2026-11/reporte-catalog-check.md`.
- **Reloj:** sin reloj, porque nadie respondió a la oferta de tarea programada. Se corre a mano con `/criterio-data-governance:governance-wake`.

La salida quedó guardada en `corridas/salida-governance-setup.md` y la corrida, registrada. Pasé `--today 2026-11-25` en cada llamada que lo acepta.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.