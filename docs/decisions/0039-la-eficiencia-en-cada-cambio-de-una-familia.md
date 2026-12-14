# 0039 · La eficiencia, en cada cambio de una familia

**Fecha:** 2026-12-14 · **Estado:** aceptada, por José el 2026-12-14 («debe ser de forma sistémica y debe estar escrito en las decisiones de diseño de cada familia de agentes: eso garantiza la calidad del producto»).

## Contexto

Las palancas del 15 de noviembre —el modelo por comando y el camino corto de los relojes— bajaron el costo
de todas las familias una vez. Desde entonces, cada cambio a una familia fue de corrección o de cobertura, y
nadie volvió a mirar su costo: se medía, pero no se exigía. Los 28 paquetes reales de diciembre lo dejaron
a la vista: la instalación es la cuarta parte del costo de una entidad (24 % a 27 % en CDO, CISO y CMO) y
los relojes, con pendientes, cuestan casi lo que un scan.

Medir sin una regla deja que el costo suba sin que nadie lo decida. Una familia que procesa bien y cuesta
el doble no es mejor producto.

## Decisión

1. **Cada familia tiene su línea base de costo**, por agente y por comando: la mediana de tokens de sus
   corridas publicadas (`plugins/criterio-server/scripts/consumo-pruebas.json`), escrita con su fecha en
   `families/criterio-<familia>/eficiencia.json`.
2. **Cada vez que se toca una familia**, quien la toca (1) mide su costo por comando contra esa línea base,
   (2) ataca el comando más caro —pasar al código lo que el modelo de lenguaje (LLM) hace a mano, acortar las
   instrucciones, no volver a procesar lo que ya está en la ficha, el modelo más pequeño que alcance— y
   (3) anota en `palancas` lo que cambió, con el antes y el después medidos.
3. **La puerta `scripts/eficiencia.py --check`** falla si un comando cuesta más de 10 % sobre su línea base
   y no hay una razón escrita en `justificaciones` de su familia. Una familia sin `eficiencia.json` también
   falla. La calidad no se compra con tokens sin que alguien lo decida por escrito.
4. **El diseño de cada familia lo dice**: `DISENO.es.md` y `DISENO.md` llevan la sección «La eficiencia, en
   cada cambio», generada por `scripts/eficiencia.py` desde `eficiencia.json` y el consumo medido, con la
   regla, la línea base, los tres comandos más caros y las palancas aplicadas. No se edita a mano.
5. **Una línea base nueva solo se fija después de una palanca medida** (`scripts/eficiencia.py --linea-base
   <familia>`), nunca para tapar una subida.

## Consecuencias

- Cada liberación dice si la familia bajó, se quedó o subió de costo, y por qué.
- Un agente nuevo, como Mercedes en la CHRO, nace con la regla: las tablas las calcula el código y el
  agente solo hace lo que el código no puede.
- La puerta mide contra lo publicado: una corrida sin publicar no cambia la línea base ni la puerta.
