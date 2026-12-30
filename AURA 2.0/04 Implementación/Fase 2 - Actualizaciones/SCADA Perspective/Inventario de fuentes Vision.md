# Inventario y contraste de las fuentes Vision

Se buscaron referencias y clases en cadenas GZIP. La revisión de eventos, permisos y vínculos completos queda pendiente en Designer.

## Archivos de origen

- ZIP Vision, SHA-256 `12501f5197da71b8d0c615707b363229f89976108ee2a5f57c5b404ba09e0f40`.
- CJ1M.csv, SHA-256 `74d287c52a3a3ebe78063936152985f0fd5a0b1395bb4022237d52f1a7b48369`.
- Copia FUXA, SHA-256 `ef84396fa50f8af8e66f77bbf67f786e8aa988c9558ad85dbef58a2b1f4384a2`.

- ZIP y carpeta extraída. 68 archivos evaluados, 0 diferencias de contenido.
- Respaldo Gateway, SHA-256 `4e3585b6f378a65cda8a4b86f2f38c92c1255b55c88aa025a651c235e4d880f9`.

Vision y AURA del respaldo comparten 68 rutas. 4 archivos difieren. 0 son exclusivos del ZIP y 0 del respaldo.

- `com.inductiveautomation.vision/windows/0.MAIN/resource.json`. Manifiesto de Vision. El binario y la miniatura tienen contenido idéntico.
- `ignition/global-props/data.bin`. Configuración global binaria. Se deja fuera del proyecto de banco.
- `ignition/global-props/resource.json`. Manifiesto de configuración global. Se deja fuera del proyecto de banco.
- `project.json`. Se genera un manifiesto nuevo con la identidad del banco.

## Correspondencia por ventana

Se recuperaron 68 tags distintos y se cotejaron 15 nombres con FUXA.

### 0.MAIN

- Destino `/`. Sinóptico, estados, contadores, mandos indicados y acceso a los diez equipos.
- Confianza alta en nombres, destino y vínculos explícitos. La semántica y las precondiciones de los mandos requieren revisión en Designer.
- Binario `1f5b2b733472bb7814ef449fce9f21ce0857455c6073d6070062066cd988daf4`. Miniatura `f2a1cfec329da568df6591362e7afbcfc42686a6f9b1b162935b242b1ecfad1f`.
- Tags explícitos (44). B1_LS_02, B1_LS_04, B1_SER_01_ENA_MAN, B1_XH_01, B1_XH_02, B1_XH_03, B1_XH_04, B1_XL_01, B1_XL_02, B1_XL_03, B1_XL_04, B1_ZS_01, B1_ZS_02, B1_ZS_03, B1_ZS_04, B1_ZS_05, B1_ZS_06, B2_VFD_01_EN_MAN, B2_XH_05, B2_XH_06, B2_XH_07, B2_XL_05, B2_XL_06, B2_XL_07, B2_ZS_07, B2_ZS_08, B2_ZS_09, B2_ZS_10, RB_ROB_01_RDY, SCD_CMD_AUT, SCD_CMD_MAN, SCD_CMD_RESET, SCD_CMD_START, SCD_CMD_STOP, SCD_EST_ALM, SCD_EST_AUT, SCD_EST_FAULT, SCD_EST_MAN, SCD_EST_REQ_RESET, SCD_EST_RUN, SCD_EST_STOP, STAT_BLUE_CNT, STAT_GREEN_CNT, STAT_RED_CNT
- Otros nombres del CSV recuperados. Sin coincidencias.
- Clases Vision. BasicContainer, ColorStateTable, EllipseShape, PMIImage, PMILabel, PMIMomentaryButton2, PMINumericLabel, PMITabStrip, PathBasedVisionShape, PathShape, RectangleShape, ShapeDelegate, ShapeGroup
- Eventos por cadenas. system.nav.centerWindow, system.nav.openWindow
- Imágenes, perfiles, consultas y tags de cliente por cadenas. Builtin/icons/48/about.png, Builtin/icons/48/table_sql_view.png, Builtin/icons/48/user1_view.png, Builtin/icons/48/warning.png, Images/Logo_Sicma21.jpg

### 1.HISTORY USER

- Destino `/audit`. Tabla con filtros de usuario y fecha y consulta SQLite de banco.
- Confianza alta en nombres, destino y vínculos explícitos. La semántica y las precondiciones de los mandos requieren revisión en Designer.
- Binario `797fc9bf345c9fafa1d5056fc381f083496cddca6342ef7dfc8f97915ef67da2`. Miniatura `a697408f7c4a1a3839c4a1be59f2d449fecdc7bc6fdf00e60dcd2fd8c609ab95`.
- Tags explícitos (0). Sin coincidencias.
- Otros nombres del CSV recuperados. Sin coincidencias.
- Clases Vision. BasicContainer, ColumnAttributesDataSet, PMIComboBox, PMIDateRange, PMIImage, PMILabel, PMITabStrip, VisionAdvancedTable
- Eventos por cadenas. Sin coincidencias.
- Imágenes, perfiles, consultas y tags de cliente por cadenas. Builtin/icons/48/about.png, Builtin/icons/48/home.png, Builtin/icons/48/table_sql_view.png, Builtin/icons/48/warning.png, Images/Logo_Sicma21.jpg, getAuditEvents

### 2.HISTORY ALARM

- Destino `/alarms`. Journal con rango temporal y dos indicadores de alarma.
- Confianza alta en nombres, destino y vínculos explícitos. La semántica y las precondiciones de los mandos requieren revisión en Designer.
- Binario `e555c895cb19861573cf5a991b3f23eb296748e8b4f6e7a51291be37f0491d7e`. Miniatura `1b60bea71b28038f5d96527eb878af37a73e8e69c575ae00a6fc028a36e893dd`.
- Tags explícitos (0). Sin coincidencias.
- Otros nombres del CSV recuperados. Sin coincidencias.
- Clases Vision. AlarmJournalTable, BasicContainer, PMIDateRange, PMIImage, PMILabel, PMITabStrip
- Eventos por cadenas. Sin coincidencias.
- Imágenes, perfiles, consultas y tags de cliente por cadenas. Alarmas_SICMA21, Builtin/icons/48/about.png, Builtin/icons/48/home.png, Builtin/icons/48/table_sql_view.png, Builtin/icons/48/user1_view.png, Images/Logo_Sicma21.jpg

### 3_HISTORY TAGS

- Destino `/trends`. Power Chart con tres contadores y selección de intervalo.
- Confianza alta en nombres, destino y vínculos explícitos. La semántica y las precondiciones de los mandos requieren revisión en Designer.
- Binario `46a88a1c8424a458f4ef7c15b33c5bdb7ff4ea2ca3407628482eecd69aa7f731`. Miniatura `3bb160243deee8c61debbe6ed10c392d97036a25340b1a01adc759a3a40c1da4`.
- Tags explícitos (0). Sin coincidencias.
- Otros nombres del CSV recuperados. Sin coincidencias.
- Clases Vision. BasicContainer, PMIEasyChart, PMIImage, PMILabel, PMITabStrip
- Eventos por cadenas. Sin coincidencias.
- Imágenes, perfiles, consultas y tags de cliente por cadenas. Builtin/icons/48/about.png, Builtin/icons/48/home.png, Builtin/icons/48/user1_view.png, Builtin/icons/48/warning.png, Historian_Sicma21, Images/Logo_Sicma21.jpg

### 4.HELP

- Destino `/help`. Información de la célula y uso del banco.
- Confianza alta en nombres, destino y vínculos explícitos. La semántica y las precondiciones de los mandos requieren revisión en Designer.
- Binario `17d3972081c88e86992751bd89bba53cf1998a5b39e689d6264a9e918b060158`. Miniatura `415b9f9b90b693e1528bc48a2afd606aed8e667763fc85445e7f4517214d0e52`.
- Tags explícitos (0). Sin coincidencias.
- Otros nombres del CSV recuperados. Sin coincidencias.
- Clases Vision. BasicContainer, PMIImage, PMILabel, PMITabStrip
- Eventos por cadenas. Sin coincidencias.
- Imágenes, perfiles, consultas y tags de cliente por cadenas. Builtin/icons/48/home.png, Builtin/icons/48/table_sql_view.png, Builtin/icons/48/user1_view.png, Builtin/icons/48/warning.png, Images/Logo_Sicma21.jpg, Images/UPC.png

### 5.RBT_FANUC

- Destino `RBT_FANUC`. Listo, habilitación y cuatro trabajos con solicitado, ocupado y terminado.
- Confianza alta en nombres, destino y vínculos explícitos. La semántica y las precondiciones de los mandos requieren revisión en Designer.
- Binario `231d5769c6a8274921e52a6854044aec73c8861423734f6ff76930e058120211`. Miniatura `f567e1af95cfecbac3fb768baef886cef3fbe7d433a0f43c3a47ba9eaee1d253`.
- Tags explícitos (14). RB_ROB_01_B1, RB_ROB_01_B2, RB_ROB_01_B3, RB_ROB_01_B4, RB_ROB_01_D1, RB_ROB_01_D2, RB_ROB_01_D3, RB_ROB_01_D4, RB_ROB_01_ENA_MAN, RB_ROB_01_RDY, RB_ROB_01_RT1_MAN, RB_ROB_01_RT2_MAN, RB_ROB_01_RT3_MAN, RB_ROB_01_RT4_MAN
- Otros nombres del CSV recuperados. Sin coincidencias.
- Clases Vision. BasicContainer, ColorStateTable, PMI2StateButton, PMIButton, PMIImage, PMILabel, PMIMomentaryButton2, PathBasedVisionShape, PathShape, ShapeDelegate, ShapeGroup
- Eventos por cadenas. system.nav.closeParentWindow
- Imágenes, perfiles, consultas y tags de cliente por cadenas. Images/Logo_Sicma21.jpg

### 6.MOTOR_1

- Destino `MOTOR_1`. Habilitación y solicitud de marcha del servo.
- Confianza alta en nombres, destino y vínculos explícitos. La semántica y las precondiciones de los mandos requieren revisión en Designer.
- Binario `b450c16563e3837d506ffa4f11027acc05fc6963f0c2809a491bbf5d602563e4`. Miniatura `c5992c8179610a5a930407c5a1b9731f0cdcfb81322b85d14e4cc5f4e3f6adc3`.
- Tags explícitos (2). B1_SER_01_ENA_MAN, B1_SER_01_STR_MAN
- Otros nombres del CSV recuperados. Sin coincidencias.
- Clases Vision. BasicContainer, PMIButton, PMIImage, PMILabel, PMINStateButton, PathBasedVisionShape, PathShape, ShapeDelegate, ShapeGroup
- Eventos por cadenas. system.nav.closeParentWindow
- Imágenes, perfiles, consultas y tags de cliente por cadenas. Images/Logo_Sicma21.jpg

### 7.MOTOR_2

- Destino `MOTOR_2`. Habilitación y tres solicitudes de frecuencia del variador.
- Confianza alta en nombres, destino y vínculos explícitos. La semántica y las precondiciones de los mandos requieren revisión en Designer.
- Binario `11606e5572556595b90f2321cb5d7357ec53c68d4f7865f759650068fdca0625`. Miniatura `d22005cfe301c9ecbc530ee55d2fd82500cfdc79cba0022cbf7706f1d8407d7b`.
- Tags explícitos (4). B2_VFD_01_EN_MAN, B2_VFD_01_F1_MAN, B2_VFD_01_F2_MAN, B2_VFD_01_F3_MAN
- Otros nombres del CSV recuperados. Sin coincidencias.
- Clases Vision. BasicContainer, PMI2StateButton, PMIButton, PMIImage, PMILabel, PMINStateButton, PathBasedVisionShape, PathShape, ShapeDelegate, ShapeGroup
- Eventos por cadenas. system.nav.closeParentWindow
- Imágenes, perfiles, consultas y tags de cliente por cadenas. Images/Logo_Sicma21.jpg

### 8.CV_1

- Destino `CV_1`. Solicitud manual y finales de carrera XH y XL.
- Confianza alta en nombres, destino y vínculos explícitos. La semántica y las precondiciones de los mandos requieren revisión en Designer.
- Binario `200496e8fcbe42e292d048e43c159ded037e78ae2db0b8ffd874bbcb79a92f58`. Miniatura `73b9d91efcc99bf230c8689b3ebbc7c0fdcf6d57abfe34a7d6ce1f548c18c04a`.
- Tags explícitos (3). B1_CV_01_MAN, B1_XH_01, B1_XL_01
- Otros nombres del CSV recuperados. Sin coincidencias.
- Clases Vision. BasicContainer, ColorStateTable, PMI2StateButton, PMIButton, PMIImage, PMILabel, PathBasedVisionShape, PathShape, ShapeDelegate, ShapeGroup
- Eventos por cadenas. system.nav.closeParentWindow
- Imágenes, perfiles, consultas y tags de cliente por cadenas. Images/Logo_Sicma21.jpg

### 9.CV_2

- Destino `CV_2`. Solicitud manual y finales de carrera XH y XL.
- Confianza alta en nombres, destino y vínculos explícitos. La semántica y las precondiciones de los mandos requieren revisión en Designer.
- Binario `bbeb2e61e0c04cc99cc3355b86acfa206b94fc08c0099dec094984edfb157cd5`. Miniatura `ecbe38f1b6a37639dbfc0cd8cda5f7f666b0735ec4fd03f6210edc3fd254ecb4`.
- Tags explícitos (3). B1_CV_02_MAN, B1_XH_02, B1_XL_02
- Otros nombres del CSV recuperados. Sin coincidencias.
- Clases Vision. BasicContainer, ColorStateTable, PMI2StateButton, PMIButton, PMIImage, PMILabel, PathBasedVisionShape, PathShape, ShapeDelegate, ShapeGroup
- Eventos por cadenas. system.nav.closeParentWindow
- Imágenes, perfiles, consultas y tags de cliente por cadenas. Images/Logo_Sicma21.jpg

### 10.CV_3

- Destino `CV_3`. Solicitud manual y finales de carrera XH y XL.
- Confianza alta en nombres, destino y vínculos explícitos. La semántica y las precondiciones de los mandos requieren revisión en Designer.
- Binario `9593dd9794b57b9783fc8fcdf4482347acba59ebde6e244a1b355ed2146018c3`. Miniatura `54825424d5c34725171ea0695b5934f6f4802aff9be95bb9643a450276b7f23b`.
- Tags explícitos (3). B1_CV_03_MAN, B1_XH_03, B1_XL_03
- Otros nombres del CSV recuperados. Sin coincidencias.
- Clases Vision. BasicContainer, ColorStateTable, PMI2StateButton, PMIButton, PMIImage, PMILabel, PathBasedVisionShape, PathShape, ShapeDelegate, ShapeGroup
- Eventos por cadenas. system.nav.closeParentWindow
- Imágenes, perfiles, consultas y tags de cliente por cadenas. Images/Logo_Sicma21.jpg

### 11.CV_4

- Destino `CV_4`. Solicitud manual y finales de carrera XH y XL.
- Confianza alta en nombres, destino y vínculos explícitos. La semántica y las precondiciones de los mandos requieren revisión en Designer.
- Binario `1e30e97fbde25fa394237213f526a5c1220ae6a2198848f286db9e9f09b55b0e`. Miniatura `39010704ec477f04aac67983dc799b3ffa69585a4c118c67ec004bb01a690da1`.
- Tags explícitos (3). B1_CV_04_MAN, B1_XH_04, B1_XL_04
- Otros nombres del CSV recuperados. Sin coincidencias.
- Clases Vision. BasicContainer, ColorStateTable, PMI2StateButton, PMIButton, PMIImage, PMILabel, PathBasedVisionShape, PathShape, ShapeDelegate, ShapeGroup
- Eventos por cadenas. system.nav.closeParentWindow
- Imágenes, perfiles, consultas y tags de cliente por cadenas. Images/Logo_Sicma21.jpg

### 12.CV_5

- Destino `CV_5`. Solicitud manual y finales de carrera XH y XL.
- Confianza alta en nombres, destino y vínculos explícitos. La semántica y las precondiciones de los mandos requieren revisión en Designer.
- Binario `25a0dda8e7a04291a2d21cf7dadc353fbe6c14a7a495c405e902c86a1cbd7fc8`. Miniatura `7fb9fddc1aa8afe794ab5c4148761da145446fc742a6e41d3e1424cc2f5a0a99`.
- Tags explícitos (3). B2_CV_05_MAN, B2_XH_05, B2_XL_05
- Otros nombres del CSV recuperados. Sin coincidencias.
- Clases Vision. BasicContainer, ColorStateTable, PMI2StateButton, PMIButton, PMIImage, PMILabel, PathBasedVisionShape, PathShape, ShapeDelegate, ShapeGroup
- Eventos por cadenas. system.nav.closeParentWindow
- Imágenes, perfiles, consultas y tags de cliente por cadenas. Images/Logo_Sicma21.jpg

### 13.CV_6

- Destino `CV_6`. Solicitud manual y finales de carrera XH y XL.
- Confianza alta en nombres, destino y vínculos explícitos. La semántica y las precondiciones de los mandos requieren revisión en Designer.
- Binario `ff2bf3bb666be8ce2e918d375121d8ee8b2f4e10ac849008b98fc31bd913d785`. Miniatura `5ceb6933dc92913b4835d79b04c045e04f489557bd0ae10c6d6d348b5882778d`.
- Tags explícitos (3). B2_CV_06_MAN, B2_XH_06, B2_XL_06
- Otros nombres del CSV recuperados. Sin coincidencias.
- Clases Vision. BasicContainer, ColorStateTable, PMI2StateButton, PMIButton, PMIImage, PMILabel, PathBasedVisionShape, PathShape, ShapeDelegate, ShapeGroup
- Eventos por cadenas. system.nav.closeParentWindow
- Imágenes, perfiles, consultas y tags de cliente por cadenas. Images/Logo_Sicma21.jpg

### 14.CV_7

- Destino `CV_7`. Solicitud manual y finales de carrera XH y XL.
- Confianza alta en nombres, destino y vínculos explícitos. La semántica y las precondiciones de los mandos requieren revisión en Designer.
- Binario `5c8a1341e794d7d2dd2f10fce3e5f4e803bbb7c744f41a4f9bafa27cdb101b79`. Miniatura `1dd4191d6e2034c359228edd31386b992d51e81f4abd9f5a29d6d319f277e113`.
- Tags explícitos (3). B2_CV_07_MAN, B2_XH_07, B2_XL_07
- Otros nombres del CSV recuperados. Sin coincidencias.
- Clases Vision. BasicContainer, ColorStateTable, PMI2StateButton, PMIButton, PMIImage, PMILabel, PathBasedVisionShape, PathShape, ShapeDelegate, ShapeGroup
- Eventos por cadenas. system.nav.closeParentWindow
- Imágenes, perfiles, consultas y tags de cliente por cadenas. Images/Logo_Sicma21.jpg
