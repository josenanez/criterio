# /criterio-roles:profile-build 

# Un perfil nuevo desde su ocupación · Banco do Brasil Sul (sintetizado) · 2026-10-15

**No escribí un borrador de perfil para la ocupación 2124-20.** El archivo del estándar que trajo la organización solo da el código y el título de cada ocupación, nada más con qué armar tareas o requisitos.

**Términos:** vigentes. José Francisco Ñáñez aceptó la versión 1.6.0 el 2026-10-15.

## La ocupación

El argumento no traía ni un código ni un cargo. Tomé la que sugieren los documentos: la única ocupación del estándar que no tiene perfil en `10-perfis/`. Las otras dos, 2124-05 y 2525-45, ya tienen el suyo, y las vacantes VG-12 y VG-15 están cubiertas por ellos.

- **2124-20 · Analista de suporte computacional / Segurança** (CBO 2002), en `00-marco/CBO2002_Ocupacoes_Oficial.csv`, línea 3.

## Por qué no hay borrador

Para esta ocupación, el motor no devuelve funciones, destrezas, conocimientos, nivel de competencia, código CIUO ni ocupaciones afines. Su única denominación es el propio título.

El archivo de la CBO de la organización trae solo el código, el título y el gran grupo. No incluye los sinónimos ni las actividades de cada ocupación. Sin funciones no hay tareas que proponer, y sin destrezas ni conocimientos no hay a qué atar un requisito. No lo escribo de memoria, así que no hay archivo en `perfiles/borradores/`.

## Lo que hace falta

- **Completar el estándar:** poner en `00-marco/` el archivo de la CBO con las actividades de la familia 2124 y, si existe, el de los sinónimos. Después, volver a correr `/criterio-roles:profile-build 2124-20`.
- **Lo que seguirá faltando:** la CBO no trae destrezas ni nivel de competencia. Aun con esos archivos, los estudios no se podrán comparar con el estándar, y `education.levels` está vacío porque la política no da la equivalencia.

## Lo que decidirá la persona cuando haya borrador

- El nivel de estudios y su equivalencia con la CINE en `education.levels`.
- Si acepta experiencia en lugar del título.
- Qué requisitos son indispensables.
- Qué excluye del estándar, con su motivo.

Ningún requisito podrá pedir edad, sexo, estado civil, fotografía ni otro dato sensible.

La corrida quedó registrada como `2026-10-15-profile-build-1`, con un hallazgo. El texto completo de esta respuesta está en `estado-talento/00000000000272-banco-do-brasil-sul-sintetizado/corridas/salida-profile-build.md`.