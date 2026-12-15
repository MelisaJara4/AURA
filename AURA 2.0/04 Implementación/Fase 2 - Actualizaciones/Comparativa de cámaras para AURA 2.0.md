# Comparativa de cámaras para AURA 2.0

*Selección de cámaras y objetivos para tres estaciones de inspección en color*

*Tabla 1. Identificación del informe*

| Campo | Dato |
| --- | --- |
| Tipo de documento | Informe técnico de selección |
| Versión | 1.1 |
| Fecha | 10 de diciembre de 2026 |
| Organización | SICMA21 |

## Control de documento

*Tabla 2. Historial de versiones*

| Versión | Fecha | Descripción del cambio |
| --- | --- | --- |
| 1.0 | 07/12/2026 | Comparación de cuatro conjuntos de cámara y objetivo para el campo de inspección confirmado. |
| 1.1 | 10/12/2026 | Comprobación de la reutilización de los objetivos Fujinon de 16 mm y justificación de la selección de 8 mm. |

## Índice

- [[#Control de documento]]
- [[#Resumen ejecutivo]]
- [[#Introducción y objetivo]]
- [[#Alcance y supuestos]]
- [[#Descripción y desarrollo]]
- [[#Análisis y resultados]]
  - [[#Reutilización de los objetivos Fujinon de 16 mm]]
- [[#Conclusiones y recomendaciones]]
- [[#Referencias]]

## Resumen ejecutivo

Se recomienda instalar **tres Daheng MER2-160-75GC-P con el objetivo Basler C23-0824-5M de 8 mm**, por **379 € por estación y 1.137 € en total** para cámaras y objetivos. A 250 mm de distancia, el conjunto cubre aproximadamente **150 × 113 mm** y representa un orificio de 10 mm con unos **95 píxeles de diámetro**. Es el conjunto de menor coste de la comparativa. El encuadre y la repetibilidad de la medida del inserto quedan pendientes de comprobar con piezas reales.

Los dos objetivos Fujinon de 16 mm admiten montura C y su campo de visión queda por debajo de los **100 × 100 mm** con las dos cámaras evaluadas, incluso a la distancia máxima de 250 mm. El objetivo de 8 mm proporciona la cobertura prevista a esa distancia.

## Introducción y objetivo

AURA 2.0 sustituirá las dos cámaras In-Sight Micro de la banda 1 y la Checker 3G1 de la banda 2. El objetivo es usar un modelo común para identificar el color, detectar la presencia de orificios y medir la posición de las piezas insertadas. Las imágenes y los resultados de inspección se guardarán juntos para preparar datos de entrenamiento. [Revisión técnica de las cámaras de AURA 2.0](../../06%20Entregables/Revisi%C3%B3n%20t%C3%A9cnica%20de%20las%20c%C3%A1maras%20de%20AURA%202.0.md)

## Alcance y supuestos

- Área de inspección confirmada de **100 × 100 mm** y detalle mínimo conocido de **10 mm**.
- Distancia de trabajo máxima de **250 mm**. Los campos de visión se estiman a esa distancia, con la cámara orientada perpendicularmente al plano de inspección. Un montaje más cercano reduce el campo de visión.
- Velocidad de banda estimada de **50–100 mm/s** a partir de 10–20 segundos por metro. Con una exposición de 1 ms, el desplazamiento durante la captura sería de 0,05–0,10 mm. Alcanzar esa exposición depende de la iluminación.
- Los precios son referencias unitarias para cámara y objetivo. La cotización deberá concretar el IVA, el transporte, las fijaciones, la iluminación, el cableado y el equipo compartido de adquisición y proceso.

## Descripción y desarrollo

Las cuatro cámaras son en color y admiten obturador global, disparo por hardware y conexión GigE con PoE. La arquitectura propuesta usa un PC compartido para medir el desplazamiento del inserto, guardar imágenes a resolución completa junto con el identificador de ciclo, la estación y el resultado, y comunicar las mediciones al PLC Siemens.

### Daheng MER2-160-75GC-P con Basler C23-0824-5M de 8 mm

La opción económica usa un sensor Sony IMX273 de 1,6 MP. El encuadre estimado cubre el área de inspección con unos 13 mm de margen vertical total a 250 mm. Conviene verificar ese margen si alguna cámara debe acercarse a la pieza. [VA Imaging, cámara y precio](https://va-imaging.com/products/1-6mp-gige-machine-vision-camera-poe-color-sony-imx273-mer2-160-75gc-p) · [Daheng, ficha técnica, p. 2](https://en.daheng-imaging.com/uploadfile/2026/0511/20260511110226602.pdf#page=2)

### Basler ace 2 a2A1920-51gcBAS con Basler C23-0824-5M de 8 mm

El sensor Sony IMX392 de 2,3 MP permite encuadrar una zona más amplia con el mismo objetivo. Da más margen para las variaciones de posición de la pieza o para acercar la cámara, con un muestreo similar al de la primera opción en el plano de inspección. [Basler, cámara y precio](https://www.baslerweb.com/en/shop/a2a1920-51gcbas/) · [Basler, especificaciones](https://docs.baslerweb.com/a2a1920-51gcbas)

### Daheng MER2-302-37GC-P con Basler C23-1224-5M de 12 mm

El sensor Sony IMX265 de 3 MP y el objetivo de 12 mm representan un orificio de 10 mm con unos 145 píxeles de diámetro. El margen vertical estimado es de solo 5 mm en total, por lo que requiere una distancia cercana al máximo y un encuadre bien centrado. [VA Imaging, cámara y precio](https://va-imaging.com/products/industrial-camera-3-02mp-gige-color-sony-imx265-mer2-302-37gc-p)

### Daheng MER2-503-23GC-P con Basler C23-1224-5M de 12 mm

El sensor Sony IMX264 de 5 MP conserva el muestreo aproximado de la opción de 3 MP y deja unos 40 mm de margen vertical total. Es la alternativa con más margen para combinar una medida fina del inserto y variación en la posición de la pieza. [VA Imaging, cámara y precio](https://va-imaging.com/de/products/5mp-gige-machine-vision-kamera-poe-farbe-sony-imx264-mer2-503-23gc-p)

## Análisis y resultados

*Tabla 3. Comparación de los cuatro conjuntos de cámara y objetivo*

| Cámara                       | Objetivo Basler    | Resolución  | Campo a 250 mm (ancho × alto) | Cámara | Objetivo | Total por estación | Ventaja principal                                                            |
| ---------------------------- | ------------------ | ----------- | ----------------------------- | -----: | -------: | -----------------: | ---------------------------------------------------------------------------- |
| **Daheng MER2-160-75GC-P**   | C23-0824-5M, 8 mm  | 1440 × 1080 | ≈150 × 113 mm                 |  273 € |    106 € |          **379 €** | Menor coste y detalle suficiente según el cálculo para un orificio de 10 mm. |
| Basler ace 2 a2A1920-51gcBAS | C23-0824-5M, 8 mm  | 1920 × 1200 | ≈200 × 125 mm                 |  359 € |    106 € |              465 € | Campo más amplio con el mismo objetivo de 8 mm.                              |
| Daheng MER2-302-37GC-P       | C23-1224-5M, 12 mm | 2048 × 1536 | ≈140 × 105 mm                 |  413 € |    106 € |              519 € | Mayor muestreo con un encuadre ajustado.                                     |
| Daheng MER2-503-23GC-P       | C23-1224-5M, 12 mm | 2448 × 2048 | ≈168 × 140 mm                 |  552 € |    106 € |              658 € | Mayor muestreo con margen para el movimiento de la pieza.                    |

La puntuación de 1 a 5 es una valoración para AURA que prioriza el coste del conjunto, el margen de encuadre y el detalle disponible para medir la posición. El muestreo estimado indica cuántos píxeles cubren una distancia física. La precisión de medida se tendrá que comprobar con la óptica calibrada, la iluminación definitiva y piezas en movimiento.

### Reutilización de los objetivos Fujinon de 16 mm

Los dos In-Sight Micro de la banda 1 llevan objetivos **Fujinon HF16HA-1B de 16 mm, f/1,4 y montura C**, según la referencia identificada en la célula. La montura es compatible con la Daheng MER2-160-75GC-P en su versión de montura C y con la Basler a2A1920-51gcBAS. El límite es óptico. Se estimó el campo de visión a partir de las dimensiones activas de cada sensor y la distancia focal, con la cámara perpendicular al plano de inspección. [Fujinon, ficha técnica, p. 1](https://www.stemmer-imagingusa.com/userfiles/product_files/fujinon-hf16ha-1b.pdf#page=1) · [Daheng, especificaciones](https://en.daheng-imaging.com/show-92-1933-1.html) · [Basler, especificaciones](https://docs.baslerweb.com/a2a1920-51gcbas)

*Tabla 4. Campo de visión estimado con los objetivos de 16 y 8 mm*

| Cámara | Fujinon 16 mm a 250 mm | Distancia aproximada para cubrir 100 × 100 mm con 16 mm | Basler 8 mm a 250 mm |
| --- | --- | ---: | --- |
| Daheng MER2-160-75GC-P | 73 × 55 mm | 445 mm | 150 × 113 mm |
| Basler ace 2 a2A1920-51gcBAS | 97 × 61 mm | 402 mm | 200 × 125 mm |

La altura del campo de visión es la dimensión más restrictiva. Con el Fujinon se obtienen solo **55 o 61 mm de altura** a la distancia máxima. Acercar la cámara reduce aún más el área visible. El objetivo de **8 mm** amplía el campo y permite encuadrar los 100 × 100 mm en una sola captura a 250 mm con ambas cámaras. Con la Daheng situada a **200 mm**, la altura estimada baja a **89 mm**. Si un soporte obliga a montar esa cámara a 200 mm, habrá que seleccionar una focal más corta para esa estación. [Basler, ficha del objetivo de 8 mm](https://docs.baslerweb.com/c23-0824-5m-p)

## Conclusiones y recomendaciones

Solicitar una [[COTIZACION]] para **tres Daheng MER2-160-75GC-P con tres objetivos Basler C23-0824-5M**. Para comprobar el encuadre sin comprar equipos de prueba, pedir al proveedor imágenes de una pieza correctamente montada y otra desalineada, tomadas con ese conjunto a la distancia prevista. Confirmar si los tres soportes permiten cubrir los 100 × 100 mm y fijar la tolerancia admisible de desplazamiento del inserto antes de validar la medida en marcha.

## Referencias

- Basler. (s. f.). [a2A1920-51gcBAS, especificaciones y precio](https://www.baslerweb.com/en/shop/a2a1920-51gcbas/).
- Basler. (s. f.). [C23-0824-5M de 8 mm, especificaciones y precio](https://www.baslerweb.com/ja-jp/shop/basler-lens-c23-0824-5m-f8mm/) y [C23-1224-5M de 12 mm, especificaciones y precio](https://www.baslerweb.com/fr-fr/shop/basler-lens-c23-1224-5m-f12mm/).
- Daheng Imaging. (s. f.). [MER2-160-75GM/C(-P), ficha técnica, p. 2](https://en.daheng-imaging.com/uploadfile/2026/0511/20260511110226602.pdf#page=2).
- Fujinon. (s. f.). [HF16HA-1B, ficha técnica, p. 1](https://www.stemmer-imagingusa.com/userfiles/product_files/fujinon-hf16ha-1b.pdf#page=1).
- VA Imaging. (s. f.). Fichas y precios de [MER2-160-75GC-P](https://va-imaging.com/products/1-6mp-gige-machine-vision-camera-poe-color-sony-imx273-mer2-160-75gc-p), [MER2-302-37GC-P](https://va-imaging.com/products/industrial-camera-3-02mp-gige-color-sony-imx265-mer2-302-37gc-p) y [MER2-503-23GC-P](https://va-imaging.com/de/products/5mp-gige-machine-vision-kamera-poe-farbe-sony-imx264-mer2-503-23gc-p).
