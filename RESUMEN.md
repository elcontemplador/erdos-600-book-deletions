# Cuánto cambia un grafo al limitar los triángulos

**elcontemplador · Problema de Erdős 600 · 29 de diciembre de 2026**

Imagina varios puntos y líneas que unen algunos pares de puntos. Cada línea debe formar parte de un triángulo. Ahora ponemos un límite al número de triángulos que puede compartir cada línea. Con el mismo número de puntos, ¿cuántas líneas caben como máximo?

Erdős preguntó qué ocurre si permitimos un triángulo más por línea y hacemos crecer el número de puntos. Conjeturó que la diferencia entre los dos máximos crece sin límite, mientras que su cociente tiende a uno. Son dos afirmaciones compatibles. Por ejemplo, entre un millón y un millón más mil hay una diferencia de mil y el cociente es apenas 1,001.

**Ambas preguntas siguen abiertas.** Hemos obtenido tres resultados parciales.

## Cuando pasamos de uno a dos triángulos

Permitamos primero que cada línea pertenezca a uno o dos triángulos. [Demostramos](TWO.md) que siempre se puede conservar al menos la mitad de las líneas de modo que cada una quede en un solo triángulo. También identificamos todos los casos en que es imposible conservar más. Sus líneas se agrupan en tetraedros y octaedros.

Hay una libertad importante en la pregunta original. Podemos volver a dibujar el grafo sobre los mismos puntos. [Aprovechando esa libertad](NINTHS.md) demostramos que, a partir de siete puntos, el máximo con dos triángulos permitidos por línea es como mucho **17/9 veces** el máximo con uno, aproximadamente **1,889**. En cuatro y seis puntos sí se alcanza el doble. Son los únicos tamaños con esa igualdad entre los que admiten algún triángulo.

La [primera versión](REWIRE.md) daba 1,98. La mejora viene de entender dos ejemplos concretos. Al octaedro al que le falta una línea le quedan 11, de las que podemos conservar exactamente 6. Si pegamos dos de estos octaedros por una línea que solo esté en un triángulo de cada uno, obtenemos 21 líneas, de las que podemos conservar exactamente 12. Demostramos que, una vez que se excluyen los bloques anteriores en cada paso, esas dos proporciones son las mejores garantías que se pueden dar.

El [manuscrito ilustrado](https://github.com/elcontemplador/regular-graph-covers/blob/753bcd721c57c087fc64ac281c83abee2e65e742/covers.pdf) reúne las demostraciones. El capítulo V se dedica al problema 600. El ejemplo de las 21 líneas aparece también al final de la [primera sección de ese capítulo](NINTHS.md#1-strong-deletion-outside-three-types-of-blocks).

## Una diferencia grande en intervalos enteros

Para cualquier límite fijo obtenemos [intervalos de tamaños consecutivos](INTERVALS.md) en los que la diferencia tiene una cota inferior grande. Para el primer par de límites hay infinitos valores iniciales $n$ para los que la garantía vale desde $n$ hasta $2n$, incluidos ambos extremos. La prueba llega un poco más allá de $2n$. Queda por saber qué ocurre en los tamaños que separan esos intervalos.

## Cuando se permiten muchos triángulos

Ahora el punto de partida es un grafo concreto que admite hasta $r$ triángulos por línea. Queremos rebajar el tope a $r-1$ borrando líneas. Para $r$ grande hemos [calculado el término principal](PROOF.md) de la proporción que hace falta borrar en el peor caso. Es el logaritmo natural de $r$ dividido por $r$. Si permitimos que queden líneas sin triángulo, ese término se reduce a la mitad.

Esta parte determina cuánto puede costar el método de borrado. Comparar directamente los mejores grafos posibles es otra cuestión.

## Cómo lo hemos comprobado

Partimos de los [avances de Juanfran Alcántara](https://erdosproblemaday.com/submission/grz42y). Las demostraciones están escritas y se pueden leer sin ejecutar código. Como control adicional, hemos recorrido todos los grafos etiquetados de hasta siete puntos para comprobar las cotas del primer caso y probado la construcción que añade líneas en ejemplos donde varios bloques comparten puntos.

El trabajo matemático, la redacción y el código se han desarrollado con OpenAI Codex (GPT-6). Otros agentes del mismo modelo han intentado encontrar fallos. Esta revisión interna deja pendiente el examen externo. El [índice en inglés](README.md) enlaza las demostraciones y explica cómo repetir los controles.
