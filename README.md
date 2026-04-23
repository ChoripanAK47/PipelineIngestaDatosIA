# Data Cleaning Script - Proyecto de Ventas

Este proyecto contiene un pipeline de limpieza y transformación de datos en Python para procesar un dataset de ventas con múltiples inconsistencias estructurales.

## Archivos del Proyecto
- `limpiador_Datos.py`: Script principal modularizado.
- `ventas_sucias.csv`: Archivo de entrada con datos crudos y errores estructurales.
- `ventas_limpias.csv`: Archivo de salida listo para análisis o ingesta a modelos.
- `README.md`: Documentación del flujo.

## Flujo General del Script

El *script* está dividido en módulos funcionalmente cohesivos para asegurar su facilidad de mantenimiento:

1. **`validacion_inicial(df)`**: 
   - Analiza el *dataset* crudo identificando la cantidad de valores nulos, campos compuestos de espacios en blanco (`" "`), registros duplicados exactos y el *Tamaño/Shape* inicial.
   - Emplea `logging` para dejar evidencia del estado de ingreso.

2. **`limpiar_datos(df)`**: 
   - Elimina la fila del id `5` que se presentaba duplicada en el archivo original.
   - Trata *Atípicos/Outliers* como la edad excesiva (ej. 150) convirtiéndolos a `NaN` para evitar sesgar el cálculo.
   - Parsea `fecha_compra` asimilando formatos mixtos (guiones vs slashes), y aislando fechas lógicamente incorrectas (como un mes 13) dejándolas en `NaT` (Not a Time).

3. **`transformar_datos(df)`**:
   - **Transformación 1:** Estandarización de texto. Pasa todos los registros de la columna `ciudad` a *Title Case* (convirtiendo `"santiago"`, `"VALPARAISO"` a un mismo formato) y `metodo_pago` a *lowercase*.
   - **Transformación 2:** Imputación de nulos numéricos. Calcula la mediana estadística de las columnas numéricas (`monto`, `edad`) para rellenar los datos nulos de forma robusta.
   - **Transformación 3:** Manejo de variables categóricas faltantes. Completa campos vacíos en la columna `nombre` utilizando el valor predeterminado de `"Desconocido"`.

4. **`validacion_post(df)`**:
   - Imprime el balance final demostrando que no existen nulos (salvo por el error nativo del cliente con la fecha), y muestra el *tamaño/shape* tras la corrección.

## Ejecución
Para procesar tus datos, simplemente ejecuta:
```bash
python limpiador_Datos.py