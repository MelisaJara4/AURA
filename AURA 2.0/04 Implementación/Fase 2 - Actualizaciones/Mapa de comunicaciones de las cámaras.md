# Mapa de comunicaciones de las cámaras

*AURA 2.0 · Fase 2 · Versión 2.4 · Propuesta para el piloto · 28 de diciembre de 2026*

Las tres cámaras **Basler ace 2 R a2A1920-51gcBAS** se conectarán a un switch Gigabit PoE dedicado a visión. El PC recibe y procesa las imágenes por la NIC 1. Para intercambiar datos con el **OMRON CJ1M-CPU21** original, se propone reutilizar KepServerEX y su conexión serie Toolbus. [Ficha técnica de Basler](https://docs.baslerweb.com/a2a1920-51gcbas) · [Comunicaciones de AURA 1.0](../../../AURA%201.0/Resumen%20del%20Proyecto%20V1.0.md) · [Cotización v2.0](COTIZACION%20v2.0.md)

## Conexiones físicas

```mermaid
flowchart TD
    C02["CAM-02 · Basler · B1/E2 · 192.168.70.12"] ---|"P1 PoE"| SWV["Switch de visión · Gigabit PoE"]
    C04["CAM-04 · Basler · B1/E4 · 192.168.70.14"] ---|"P2 PoE"| SWV
    C07["CAM-07 · Basler · B2/E7 · 192.168.70.17"] ---|"P3 PoE"| SWV
    SWV ---|"P4 a NIC 1 · Ethernet"| PC["PC de visión · NIC 1 192.168.70.10"]
    PC <-->|"NIC 2 · OPC UA por red OT"| KEP["Estación de supervisión · KepServerEX"]
    KEP <-->|"Toolbus serie existente"| PLC["PLC original · OMRON CJ1M-CPU21"]

```

| Equipo e interfaz | IP | Conexión | Cable |
| --- | --- | --- | --- |
| CAM-02 · Banda 1, estación 2 · RJ45 | `192.168.70.12/24` propuesta | Visión P1 PoE | Ethernet Cat 6A S/FTP |
| CAM-04 · Banda 1, estación 4 · RJ45 | `192.168.70.14/24` propuesta | Visión P2 PoE | Ethernet Cat 6A S/FTP |
| CAM-07 · Banda 2, estación 7 · RJ45 | `192.168.70.17/24` propuesta | Visión P3 PoE | Ethernet Cat 6A S/FTP |
| PC de visión · NIC 1 Gigabit | `192.168.70.10/24` propuesta | Visión P4 · enlace de datos | Ethernet Cat 6A S/FTP |
| PC de visión · NIC 2 Ethernet | Por asignar en la red OT | Red OT → servidor OPC UA | Ethernet Cat 6A S/FTP, si hace falta un latiguillo |
| Estación de supervisión · KepServerEX | IP y endpoint OPC UA por verificar | Red OT y puerto serie hacia PLC | Cableado existente |
| PLC original · OMRON CJ1M-CPU21 | No aplica al enlace serie | Toolbus serie ↔ KepServerEX | Cable serie existente |

**Switch de visión.** Mínimo cuatro puertos Gigabit RJ45. Tres deben suministrar PoE activo **IEEE 802.3af** para las cámaras y el cuarto conecta la NIC 1 del PC. Se especifica un presupuesto PoE disponible de **al menos 46,2 W** con la fuente ofertada para reservar hasta 15,4 W por puerto en los tres enlaces simultáneos. PoE lleva datos y alimentación a cada cámara por el mismo cable. P1–P4 son etiquetas del esquema. Confirmar su correspondencia con los puertos físicos del equipo ofertado. [Basler, especificaciones generales](https://docs.baslerweb.com/a2a1920-51gcbas#general-specifications) · [Potencia por puerto PoE tipo 1](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/infra/poe/poe-configuration-guide/g-poe/c-poe.html)

**Cableado.** Cuatro latiguillos industriales Cat 6A S/FTP de cobre, con cubierta PUR y RJ45 macho apantallado en ambos extremos. Tres conectan y alimentan las cámaras por PoE, y el cuarto une el switch de visión con el PC. Prever un latiguillo adicional si la NIC 2 necesita conectarse a la red OT. [Basler, conector Ethernet](https://docs.baslerweb.com/a2a1920-51gcbas#ethernet-connector)

**IP propuestas para visión.** Se propone la subred privada `192.168.70.0/24` (máscara `255.255.255.0`) para separar el tráfico de las cámaras de la red OT. Las terminaciones `.12`, `.14` y `.17` remiten a las estaciones 2, 4 y 7. La terminación `.10` identifica la NIC 1 del PC de visión. Las cámaras y la NIC 1 se configuran sin puerta de enlace.

**Antes de configurar**, verificar que la subred propuesta esté libre, que no se solape con la red OT ni con otras redes existentes y que las IP estén disponibles. Si el rango ya está en uso, elegir otra subred privada libre y conservar las terminaciones si están disponibles. Asignar a la NIC 2 una IP disponible en la red OT y comprobar el acceso a KepServerEX. Mantener ambas NIC sin puente ni reenvío entre ellas. El OMRON se comunica por Toolbus serie, por lo que este enlace no lleva IP.

**Intercambio con OMRON.** El PC de visión actuará como cliente OPC UA y KepServerEX intercambiará los datos con el PLC por el enlace serie Toolbus documentado en AURA 1.0. Confirmar el estado y la licencia del servidor, su endpoint y las variables disponibles. Habilitar primero la lectura y reservar permisos de escritura para las variables de resultado de visión acordadas. [TFG, §3.9.1, pp. 139–148 (PDF 141–150)](../../../AURA%201.0/TESIS%20-%20SICMA21/5.%20Documentacion%20Final/Documentacion/Dise%C3%B1o%20y%20puesta%20a%20punto%20de%20una%20c%C3%A9lula%20rob%C3%B3tica%20industrial_Integraci%C3%B3n%20de%20las%20capas%20de%20Campo%2C%20Control%20y%20Supervisi%C3%B3n%20-%20Andr%C3%A9s%20Villegas.pdf#page=141) · [Propiedades de acceso a variables en Kepware](https://support.ptc.com/help/kepware/kepware_server/en/kepware/server/properties-tag.html)

## Intercambio durante una inspección

1. **PLC → PC.** El sensor confirma posición. El PLC publica una solicitud persistente con estación e identificador de ciclo. El PC acusa recibo y dispara por software la Basler de esa estación con el SDK pylon sobre GigE Vision. [Basler, especificaciones generales](https://docs.baslerweb.com/a2a1920-51gcbas#general-specifications)
2. **Cámara → PC.** La cámara devuelve la imagen por el mismo enlace Ethernet. El PC realiza la inspección y guarda la imagen con estación, ciclo y resultado.
3. **PC → PLC.** El PC publica el resultado con el mismo identificador y estación, el estado `OK`, `NG` o `ERROR` y la medida que corresponda. El PLC confirma la lectura y aplica la lógica de la estación. Ante pérdida de comunicación, imagen ausente o tiempo excedido, registrar la inspección como inválida y aplicar el tratamiento de fallo definido para esa estación.

Si el disparo por software no cumple la ventana de captura, evaluar un disparo por hardware desde el sensor o desde una salida del PLC hacia la entrada optoacoplada de la Basler, mediante su conector de E/S M8 de seis contactos. Confirmar los niveles y el conexionado con el esquema de Basler antes de asignar bornas. La imagen seguirá llegando al PC por GigE. [Basler, conector de E/S](https://docs.baslerweb.com/a2a1920-51gcbas#io-connector)

## Validación pendiente

- [ ] Confirmar que la subred de visión propuesta esté libre y que ni la subred ni las IP previstas entren en conflicto con la red OT u otras redes existentes.
- [ ] Confirmar recorridos, espacio y alimentación del switch de visión, puertos OT y entradas de los sensores.
- [ ] Verificar el enlace serie Toolbus, el acceso OPC UA y las variables de lectura y escritura para la solicitud, el resultado y la confirmación de cada inspección.
- [ ] Probar una estación con piezas reales. Comprobar el encuadre, los tiempos de disparo y respuesta, y la correspondencia de imagen y resultado con el ciclo.
- [ ] Probar las tres estaciones con capturas simultáneas al ritmo máximo previsto. Verificar pérdidas de imagen, latencia, procesamiento y escritura en disco. Si el enlace P4–NIC 1 negocia a 1 Gb/s, las tres cámaras comparten esa capacidad. Si aparecen pérdidas o retrasos, ajustar la cadencia o la transmisión por cámara y volver a medir.
- [ ] Simular cámara desconectada, PC no disponible y respuesta tardía. Verificar que el PLC registra el fallo y no aplica un resultado de otro ciclo.
