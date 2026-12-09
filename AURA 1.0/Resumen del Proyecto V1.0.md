
Resumen del Proyecto - [[Diseño y puesta a punto de una célula robótica industrial_Integración de las capas de Campo, Control y Supervisión - Andrés Villegas.pdf]]
**Autor:** Andrés Mauricio Villegas Zapata
**Institución:** Universitat Politècnica de Catalunya (UPC) - Escola d'Enginyeria de Barcelona Est (EEBE)
**Empresa Colaboradora:** SICMA21

## 1. Introducción y Objetivos
El proyecto se centra en la optimización de una célula robótica industrial perteneciente a la empresa **SICMA21**, con el objetivo de convertirla en una herramienta educativa integral para la formación en automatización industrial (Industria 4.0).

*   **Problema principal:** La célula carecía de una integración completa entre las capas de Campo, Control y Supervisión de la pirámide CIM, lo que limitaba su uso práctico.
*   **Objetivo general:** Diseñar e implementar un sistema automatizado que integre sensores, actuadores, un PLC y un sistema SCADA/HMI para simular condiciones reales de manufactura.
*   **Alcance:** Se abordan únicamente las tres primeras capas de la pirámide CIM (Campo, Control y Supervisión), dejando fuera la integración con sistemas MES o ERP en esta fase, aunque preparando el terreno para futuras ampliaciones.

## 2. Arquitectura del Sistema y Tecnologías
El sistema se compone de una arquitectura robusta que integra hardware y software industrial:

*   **Hardware de Campo y Control:**
    *   **PLC:** OMRON CJ1M CPU21 con tarjetas de Entradas/Salidas y módulo DeviceNet.
    *   **Robot:** FANUC M6iB (6 grados de libertad) con controladora R-J3C.
    *   **Actuadores:** Servoamplificador Beckhoff AX2003-AS, Variador de Frecuencia Siemens Sinamic V20, y cilindros neumáticos FESTO.
    *   **Sensórica:** Sensores de posición, magnéticos, de color, cámaras de inspección (Cognex) y escáner.
*   **Software Utilizado:**
    *   **Diseño:** Autodesk Inventor, EPLAN (eléctrico), FluidSIM (neumático).
    *   **Programación PLC:** CX-Programmer (OMRON).
    *   **Programación Robot:** ROBOGUIDE.
    *   **Comunicaciones:** KepServerEX 6 (Gateway).
    *   **Supervisión:** SCADA Ignition.

## 3. Comunicaciones Industriales
Se implementaron dos protocolos principales:
1.  **DeviceNet (PLC - Robot FANUC):** Utilizado para el intercambio de señales (habilitación, petición de tareas, estados de ocupación, etc.). Fue necesario crear manualmente el archivo EDS del robot.
2.  **OPC UA (PLC - SCADA):** El PLC OMRON se comunica vía serial (Toolbus) con KepServerEX, el cual actúa como servidor OPC UA para que el SCADA Ignition (cliente) pueda leer y escribir las variables del proceso.

## 4. Metodología y Desarrollo
El proyecto se estructuró en cinco fases, desde el análisis inicial hasta las pruebas finales:

*   **Diseño Mecánico, Eléctrico y Neumático:** Se diseñaron e implementaron los planos y montajes necesarios para soportar los sensores y actuadores en las bandas transportadoras, además de los tableros de potencia y control.
*   **Programación del PLC:** Se utilizó una combinación de lenguajes:
    *   **Ladder (KOP):** Para el mapeo de entradas/salidas (desacoplamiento hardware-software), gestión de alarmas, fallos y modos de operación.
    *   **SFC (Grafcet/GEMMA):** Para la secuencia automática del proceso, dividida en estados clave (P0: Parada inicial, P1: Arranque, P2: Standby, P3: Producción automática, P4: Parada normal, P5: Fallo).
*   **Programación del Robot FANUC:** Se definieron puntos de referencia y cuatro tareas principales (T1 a T4) solicitadas por el PLC para manipular las piezas.
*   **Desarrollo del SCADA (Ignition):** Se creó un entorno de supervisión con gestión de usuarios (roles de Administrador, Operador y Mantenimiento), históricos de variables (Historian), registro de alarmas (Alarm Journal) y pantallas de control (principal, históricos, popups de control manual).

## 5. Pruebas y Resultados
Se realizaron pruebas FAT (Factory Acceptance Test) y SAT (Site Acceptance Test), divididas en tres bloques:
1.  **Pruebas de E/S Físicas:** Verificación del cableado y mapeo de sensores y actuadores.
2.  **Pruebas de Funcionalidad:** Validación de las transiciones de estado GEMMA, cambios de modo (Manual/Automático), paradas seguras y gestión de fallos.
3.  **Pruebas de Comunicación:** Comprobación de la conectividad OPC UA, lectura/escritura de variables y actualización en tiempo real de alarmas y tendencias.

**Resultado:** Todas las pruebas fueron satisfactorias (OK), confirmando la fiabilidad del sistema.

## 6. Conclusiones y Trabajo Futuro
*   **Conclusión:** Se logró poner a punto la célula, integrándola exitosamente en las capas de campo, control y supervisión.
*   **Limitaciones:** No se pudo completar la programación de las cámaras de inspección por falta de tiempo, aunque las señales quedaron conectadas.
*   **Trabajo Futuro:**
    *   Optimizar el diseño mecánico para reducir vibraciones.
    *   Incorporar más sensores.
    *   Integrar la célula con sistemas MES y ERP (capas superiores de la pirámide CIM) aprovechando el servidor OPC UA ya implementado.

## 7. Presupuesto
El coste total estimado del proyecto asciende a **6.705,5 €**, considerando mano de obra (654 horas), procesamiento de materiales, cableado, actuadores y licencias de software (algunas de estudiante o demo). Gran parte del hardware (PLC, robot, sensores) fue proporcionado por SICMA21.

---
*Nota: El documento incluye anexos extensos con los planos mecánicos y eléctricos detallados, así como el código de programación y capturas de pantalla de las configuraciones.*