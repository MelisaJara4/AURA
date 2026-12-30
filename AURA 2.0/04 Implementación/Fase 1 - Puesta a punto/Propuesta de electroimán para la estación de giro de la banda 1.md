# Propuesta de electroimán para la estación de giro de la banda 1

**18 de diciembre de 2026 · Fase 1 · Incidencia D-03 · Propuesta para cotizar y ensayar**

## Situación actual

La estación 2 debe girar 90° un cubo de PLA de unos 50 g. Según la observación en la célula, la ventosa artesanal sujeta el cubo de forma irregular. El diagnóstico también identifica el roce con la banda como causa del giro incompleto. es decir, la idea inicial de esa estacion era girar el cubo solo usando las paredes metalicas, esto mostro ser ineficiente debido a la friccion y movimiento continuo de la banda, para corregir este problema instalaron la ventosa con intencion de que esta ayudaria a sujetar el cubo a las paredes y que completara el giro; eso es lo que esta a dia de hoy y que mostro no solucionar el problema, puede que el problema con la ventosa sea debido a que la venturi de la ventosa es un elemento diy que se imprimio en 3d. La propuesta consiste en sustituir la ventosa y las paredes móviles que arrastran el cubo por un electroimán montado en el eje de salida del actuador giratorio. [Diagnóstico D-03](../../00%20Diagn%C3%B3stico/Informe%20inicial%20de%20la%20celda.md#D-03%20%E2%80%94%20Estaci%C3%B3n%20de%20giro)

## Montaje y funcionamiento propuestos

Montar el electroimán verticalmente sobre el cubo, concéntrico con el eje de giro, mediante un adaptador desmontable. Incrustar en la cara superior del cubo un disco plano de acero bajo en carbono, centrado, con la superficie expuesta y a ras del PLA. El disco debe cubrir la cara polar completa y quedar fijado al cubo para transmitir el giro.

El ciclo propuesto es posicionar el cubo bajo el eje, energizar el electroimán, girar 90°, desenergizar, liberar el cubo hacia la siguiente estación y retornar a origen. Para el primer ensayo se propone detener la banda durante el giro y mantener el cubo apoyado. Al retirar las paredes móviles, hay que comprobar qué elemento centra y detiene la pieza. Si hace falta un tope o una guía fija, debe quedar fuera del recorrido de las esquinas durante el giro.

El inventario CAD identifica un Festo DRVS-16-90-P, un actuador de giro que no aporta carrera vertical. Si se confirma esa configuración en la célula, el adaptador debe dejar pasar el cubo a la entrada y a la salida, y a la vez acercar la cara polar lo suficiente para sujetar el disco. Medir ambas holguras antes de fabricar el adaptador. La ficha del Festo indica 25 N de carga axial máxima y 2 N·m de par teórico a 6 bar. Son referencias para revisar las cargas del montaje, el efecto de un atasco y la presión real. [Inventario CAD, estación 2](Componentes.md#02.2-EST%202%20%C2%B7%20Estaci%C3%B3n%202%20%C2%B7%20Giro%20de%20la%20pieza) · [Ficha Festo, p. 1](https://www.festo.com/ch/de/a/download-document/datasheet/1845713#page=1)

## Justificación y selección preliminar

Un cubo de 50 g pesa aproximadamente 0,49 N, antes de añadir el disco. Con el cubo apoyado, el criterio de selección es el par que transmite el contacto entre el disco y el electroimán antes de que el cubo resbale, además de la liberación al cortar corriente. Un cabezal pequeño reduce la masa añadida al eje. El entrehierro, el espesor del acero y la superficie que cubre los polos determinan la fuerza de agarre real. [Kendrion, factores de sujeción y fuerza residual](https://www.kendrion.com/en/products-services/solenoids-actuators/holding-magnets)

El **Hyab 71-1212-24-JS de Ø12 mm y 10 N** es la primera opción para el prototipo. El **Hyab 71-1515-24-JS de Ø15 mm y 20 N** es la segunda opción para cotizar. Hyab declara esas fuerzas de arranque perpendicular sobre acero S235JR pulido de 10 mm de espesor. Las fichas indican espesores mínimos de placa de contacto de 1 mm y 2 mm, respectivamente. Conviene pedir la fuerza estimada con el disco del prototipo y el entrehierro medido. [Ficha Hyab de 10 N](https://hyab.com/product.php?id=600264&lang=en&pro=Electrical+holding+magnet+12x12mm+M3x6+24VDC+1W+10N) · [Ficha Hyab de 20 N](https://hyab.com/product.php?id=600288&lang=en&pro=Electrical+holding+magnet+15x15mm+M4x6+24VDC+1%2C4W+20N)

## Materiales del prototipo

| Cantidad | Material o componente | Especificación propuesta |
| --- | --- | --- |
| 1 | Electroimán de sujeción | Hyab 71-1212-24-JS, 24 V CC, Ø12 × 12 mm, 1 W, 8 g y rosca M3 × 6 mm. Alternativa Hyab 71-1515-24-JS, Ø15 × 15 mm, 1,4 W, 12 g y rosca M4 × 6 mm. |
| 1 por cubo | Disco de acero bajo en carbono | S235JR o equivalente. Para la primera muestra, Ø12 mm como mínimo para cubrir los polos si queda centrado. Proponer 2 mm de espesor como punto de partida y confirmar la medida con el proveedor. |
| 1 | Cubo de PLA de prueba | Geometría exterior del cubo actual y alojamiento centrado para el disco, con la cara de acero a ras. Puede usarse epoxi bicomponente compatible con PLA y acero para la muestra. Comprobar la fijación frente al giro y la tracción. |
| 1 juego | Adaptador al eje y tornillería | Adaptador ligero de aluminio, dimensionado tras medir el eje y la altura del cubo. Tornillo compatible con el electroimán y de longitud acorde con la profundidad roscada. |
| 1 juego | Mando y cableado | Alimentación de 24 V CC, salida o etapa de conmutación apta para bobina CC, supresión de sobretensión y cable flexible con alivio de tracción. Confirmar la salida disponible y prever el recorrido del cable durante los 90°. |

## Comprobaciones pendientes

- [ ] Confirmar el actuador instalado. Medir la holgura entre eje y cubo, la variación de altura de las piezas y el espacio de entrada, giro y salida.
- [ ] Ensayar la toma y la liberación del cubo con el disco real, incluido el posible agarre residual con la bobina desenergizada. Verificar que la fijación del disco aguanta los ciclos.
- [ ] Comparar el ángulo final del eje y del cubo durante ciclos consecutivos al ritmo previsto. La pieza debe completar el giro dentro de la tolerancia de la estación siguiente y salir sin arrastre antes de que el eje vuelva a origen. Registrar la tolerancia requerida, el tiempo de ciclo y el resultado.

[Registro de trabajo de AURA 2.0](../../Tareas.md)
