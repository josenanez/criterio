# /criterio-roles:roles-setup talento/00000000000272-banco-do-brasil-sul-sintetizado

Norma ya está configurada para Banco do Brasil Sul (sintetizado), periodo 2026-09. El primer reporte muestra una señal: el perfil de Analista de Desenvolvimento de Sistemas pide una certificación que ninguna de sus tareas justifica.

**Qué encontré y qué decidí:**
- **Carpetas en portugués:** la carpeta del argumento existe, pero el motor no la propuso porque sus subcarpetas tienen nombres en portugués. Por ejemplo, los perfiles están en `10-perfis/` y no en `10-perfiles/`. El inventario dio 10 archivos, 6 de ellos fuera de la estructura recomendada. Los procesé donde están y no moví ni renombré nada.
- **Estándar CBO 2002:** se procesa. El código 2525-45 trae «Analista financeiro / Crédito». La descarga solo trae el código y el título de cada ocupación, sin actividades ni nivel, así que no se puede calcular lo que le falta a un perfil frente al estándar ni el nivel de estudios.
- **Lo que la política no dice:** ni cada cuántos meses se revisa un perfil ni la equivalencia de los estudios con la CINE. Esos dos campos quedaron vacíos.
- **Lo prohibido pedir:** dejé la propuesta por defecto (edad, sexo, estado civil y fotografía), porque nada en lo que se dio la contradecía.
- **Configuración:** quedó en `.criterio/perfiles/00000000000272/config.json`, y el estado en `estado-talento/00000000000272-banco-do-brasil-sul-sintetizado`.
- **Marca:** no dejé el archivo `_CRITERIO_TALENTO.txt` en la carpeta, porque nadie autorizó la marca.
- **Términos 1.6:** los mostré tal cual y los registré como aceptados por José Francisco Ñáñez. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-roles-1.6.0-2026-10-15.md` y en el `.pdf` del mismo nombre.
- **Ficha:** la primera vez que calculé, el motor la rechazó porque había escrito las preguntas como texto suelto y espera pares pregunta/respuesta. La corregí y volví a calcular.

Los dos perfiles tienen su código CBO y ese código está en el estándar. La decisión sobre la certificación es de quien aprueba el perfil.

# Los perfiles contra su ocupación · Banco do Brasil Sul (sintetizado) · periodo 2026-09

**Entidad:** Banco do Brasil Sul (sintetizado) (00000000000272) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Norma, versión 1.6.0 · **Comando:** `profile-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un requisito del perfil no se apoya en ninguna de sus tareas (`requirement_without_task`) | analista-sistemas · Analista de Desenvolvimento de Sistemas: el requisito R3 «Certificação em computação em nuvem (AWS ou Azure).» no se apoya en ninguna tarea del perfil | — | — | — | `10-perfis/perfil_analista-sistemas.docx` |

## El resultado

| Perfil | Ocupación | Nivel | Estudios | Requisitos | Tareas | Del estándar sin recoger | Revisión |
|---|---|---|---|---|---|---|---|
| analista-credito · Analista de Crédito Sênior | 2525-45 · Analista financeiro / Crédito | — | Superior completo em Economia, Administração ou Engenharia | 2 | 1 | 0 | — |
| analista-sistemas · Analista de Desenvolvimento de Sistemas | 2124-05 · Analista de desenvolvimento de sistemas | — | Superior completo em Ciência da Computação, Engenharia de Software ou Sistemas de Informação | 3 | 2 | 0 | — |

El perfil lo aprueba una persona: aquí se dice qué le falta frente a su ocupación y qué requisito no se apoya en una tarea.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cada cuántos meses se revisa un perfil? → La política no lo dice; profiles.review_months queda vacío.
- ¿Qué nivel de la CINE corresponde a cada nivel de estudios de la organización? → La política no lo dice; education.levels queda vacío.
- ¿Dónde están los perfiles y el estándar? → En 10-perfis/ y 00-marco/CBO2002_Ocupacoes_Oficial.csv; se procesaron donde están, sin mover nada.

## Fuentes

- `10-perfis/perfil_analista-sistemas.docx`
- Fuentes técnicas: F-06 (families/criterio-chro/FUENTES.es.md)

**Cuándo vuelvo:** sin reloj. No dejé ninguna tarea programada porque nadie dio el sí en esta sesión. A mano se corre con `/criterio-roles:roles-wake`.

La corrida quedó registrada como `2026-10-15-roles-setup-1`, con la salida en `estado-talento/00000000000272-banco-do-brasil-sul-sintetizado/corridas/salida-roles-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.