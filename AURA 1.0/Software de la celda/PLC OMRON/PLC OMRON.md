# PLC OMRON

## Files

- [Programación_Celula_Fanuc_S21.cxp](Programaci%C3%B3n_Celula_Fanuc_S21.cxp) and [Programación_Celula_Fanuc_S21_V2.cxp](Programaci%C3%B3n_Celula_Fanuc_S21_V2.cxp) are the editable CX-Programmer projects for the cell. The filenames identify two versions. The copy installed on the CJ1M-CPU21 is unverified.
- [Comm_DeviceNET.cin](Comm_DeviceNET.cin) is the DeviceNet configuration file. [EDS_FANUC](EDS_FANUC/) holds the FANUC device description and icon. [SCADA_PLC.cdm](SCADA_PLC.cdm) is a CX-Server project file. The `.bak` and `.opt` files are retained alongside their companion files. [Omron CX-Programmer datasheet, p. 5](https://www.ia.omron.com/data_pdf/cat/cx-programmer_ds_e_12_1.pdf?id=1605#page=5)

## How to use

Open a working copy of either `.cxp` in CX-Programmer in offline mode. Compare the two projects before choosing a baseline. Use the [thesis draft, §§ 3.7.2 and 5.3](../../TESIS%20-%20SICMA21/4.%20Documento%20Borrador/V2%20TFG%20Oficial.docx) for the Ladder and SFC design and the [OPC UA notes](../OPC%20UA/OPC%20UA.md) for the SCADA signal list.
