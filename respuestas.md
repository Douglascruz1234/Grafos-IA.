# Respuestas del Taller BFS, DFS y A*

## Preguntas de análisis

### ¿Cuáles son los vecinos de A?

Los vecinos de A son B y C porque son los nodos que están conectados directamente con A.

### ¿Qué nodos no tienen salida?

Los nodos D y F no tienen salida porque después de llegar a ellos ya no hay otro nodo al que puedan ir.

### ¿Qué rutas posibles existen desde A hasta F?

Las rutas que encontré son:

- A → C → F
- A → B → E → F

---

## Parte A: Comprensión

### ¿Por qué BFS encuentra el camino más corto en grafos sin pesos?

Porque va revisando primero los nodos que están más cerca del inicio. Como todos los movimientos valen lo mismo, el primer camino que encuentra hasta la meta es el más corto.

### ¿Por qué DFS puede encontrar una ruta más larga?

Porque primero sigue un solo camino hasta donde pueda llegar y después regresa para revisar otras opciones. Por eso puede encontrar un camino más largo.

### ¿Qué ventaja tiene A* frente a BFS?

La ventaja es que A* usa una heurística para calcular qué camino parece acercarse más a la meta. Gracias a eso normalmente explora menos nodos y llega más rápido.

### ¿Qué ocurre si la heurística sobreestima el costo real?

Puede hacer que A* no encuentre el camino más corto porque la estimación ya no sería correcta.

### ¿Por qué es útil imprimir la frontera durante la depuración?

Porque permite ver qué nodos faltan por revisar y ayuda a encontrar errores si el algoritmo no está funcionando como debería.

---

## Reflexión final

Durante el desarrollo de este taller aprendimos cómo funcionan los algoritmos BFS, DFS y A*. Al principio fue un poco complicado entender las diferencias entre ellos, pero al implementarlos en Python y probarlos con distintos ejemplos logramos comprender mejor su funcionamiento. El algoritmo que nos resultó más fácil de depurar fue BFS porque sigue un orden claro utilizando una cola, lo que permitió observar fácilmente el recorrido de los nodos y detectar errores. El problema que apareció con mayor frecuencia fue la ubicación de algunos archivos dentro del proyecto y errores de indentación en Python, ya que estos impedían ejecutar correctamente los programas. Una vez corregidos esos inconvenientes, los algoritmos funcionaron como se esperaba. Consideramos que BFS es la mejor opción cuando se necesita encontrar el camino más corto en un grafo sin pesos. DFS es útil cuando se desea explorar una ruta hasta el final antes de probar otras alternativas. Por su parte, A* es la opción más eficiente cuando se busca llegar a la meta explorando menos nodos gracias al uso de una heurística. Este taller nos permitió reforzar nuestros conocimientos sobre algoritmos de búsqueda y mejorar nuestras habilidades de programación en Python.
