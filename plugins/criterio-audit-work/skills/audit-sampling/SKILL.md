---
name: audit-sampling
description: "Las muestras de cada prueba de auditoría: la aleatoria se reproduce con su semilla, ninguna aleatoria va sin semilla y ninguna queda por debajo del mínimo de la metodología. Úsalo al revisar los papeles de trabajo de una prueba por muestreo. Audit sampling, sample seed, reproducibility."
---

# El muestreo

`20-trabajos/muestras.*`: una fila por muestra, con trabajo, prueba, poblacion (el archivo de la población, con una columna `id`), tamano, metodo (aleatorio o de juicio), semilla y seleccionados (los identificadores, separados por espacios o comas).

La muestra aleatoria la reproduce cualquiera: los identificadores de la población ordenados y `random.Random(semilla).sample` con el tamaño registrado. El mínimo lo fija la metodología de la organización en `methodology.sampling.min_size`.

| Lo que encuentra | Señal |
|---|---|
| Una muestra aleatoria que su semilla no reproduce sobre su población | `sample_not_reproducible` |
| Una muestra por debajo del mínimo de la metodología | `sample_below_minimum` |
| Una muestra aleatoria sin semilla | `sample_without_seed` |

## Lo que no se hace

No se elige el tamaño ni el método: los fija la metodología. El código comprueba que la muestra se pueda reproducir.
