# Cotización de cámaras y red de visión para AURA 2.0

*Versión 2.0 · SICMA21 · Actualizada el 28 de diciembre de 2026 · Solicitud de oferta*

Solicitamos cotización para equipar las estaciones 2 y 4 de la banda 1 y la estación 7 de la banda 2 con tres cámaras en color, tres objetivos, un switch PoE con fuente y cuatro cables Ethernet industriales. La célula utilizará el PLC OMRON CJ1M-CPU21 original y su enlace serie existente. Indiquen precio unitario y total por partida, IVA, transporte a España, plazo de entrega, garantía y validez de la oferta.

## Material y precios de referencia

| Material                                                             | Referencia                                                                                                                                     | Cantidad | Destino                                                      | Precio unitario ref. |   Importe ref. |
| -------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- | -------: | ------------------------------------------------------------ | -------------------: | -------------: |
| Cámara en color, montura C, 1920 × 1200, GigE PoE                    | [Basler ace 2 R a2A1920-51gcBAS, ref. 107823](https://www.baslerweb.com/en/shop/a2a1920-51gcbas/)                                                   |        3 | Estaciones 2, 4 y 7                                          |             359,00 € |     1.077,00 € |
| Objetivo de 8 mm, montura C                                          | [Basler C23-0824-5M, ref. 2200000568](https://www.baslerweb.com/en/shop/basler-lens-c23-0824-5m-f8mm/)                                         |        3 | Uno por cámara                                               |             106,00 € |       318,00 € |
| Switch Gigabit PoE con fuente                                        | Mínimo 4 × RJ45 Gigabit, 3 con PoE IEEE 802.3af y presupuesto PoE de 46,2 W                                                                |        1 | Red de visión                                                |          Por cotizar |    Por cotizar |
| Latiguillo Ethernet industrial para cámara                           | Cat 6A S/FTP, RJ45 apantallado en ambos extremos, apto para Gigabit y PoE                                                                     |        3 | CAM-02 → P1, CAM-04 → P2 y CAM-07 → P3 del switch de visión   |          Por cotizar |    Por cotizar |
| Latiguillo Ethernet industrial para PC                               | Cat 6A S/FTP, RJ45 apantallado en ambos extremos, apto para Gigabit                                                                           |        1 | Switch de visión P4 → PC NIC 1                               |          Por cotizar |    Por cotizar |
| **Subtotal de referencia de cámaras y objetivos**                    |                                                                                                                                                |          |                                                              |                      | **1.395,00 €** |

El subtotal suma los precios públicos netos de las cámaras y los objetivos, sin IVA ni transporte. Quedan por cotizar el switch con fuente y los cables. El PC, el PLC, la iluminación y los soportes quedan fuera de estas partidas.

## Requisitos para la oferta

- **Cámaras y objetivos.** Captura en color con obturador global, exposición ajustable, disparo por software y por hardware, y GigE Vision con PoE IEEE 802.3af. Con la Basler y el objetivo de 8 mm se estima un campo de 200 × 125 mm a 250 mm. Confirmar un campo útil de al menos 100 × 100 mm a la distancia prevista en cada estación. La configuración debe distinguir el color, detectar orificios de 10 mm y permitir medir la posición de un inserto. [Ficha técnica de Basler](https://docs.baslerweb.com/a2a1920-51gcbas) · [Comparativa y cálculo del campo de visión](Comparativa%20de%20c%C3%A1maras%20para%20AURA%202.0.md)
- **Switch y fuente.** Cotizar un switch con al menos cuatro puertos Gigabit RJ45, tres con PoE activo IEEE 802.3af para alimentar las cámaras por el cable de datos y uno para el PC. La fuente ofertada debe permitir un presupuesto PoE disponible de al menos 46,2 W para los tres puertos simultáneos, calculado a 15,4 W por puerto. [Potencia por puerto PoE tipo 1](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/infra/poe/poe-configuration-guide/g-poe/c-poe.html)
- **Cables.** Cotizar latiguillos industriales de cobre con cubierta PUR y RJ45 macho apantallado en ambos extremos. Indicar el precio de un latiguillo adicional como opción, por si hace falta conectar la NIC 2 del PC de visión a la red OT. [Mapa de conexiones](Mapa%20de%20comunicaciones%20de%20las%20c%C3%A1maras.md#Conexiones%20físicas)

[Consulta de cotización original](COTIZACION.md)
