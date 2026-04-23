import pandas as pd
import numpy as np
import logging

# Configuración del logging para asegurar la trazabilidad del proceso
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def cargar_datos(filepath):
    """Carga el dataset desde la ruta especificada."""
    return pd.read_csv(filepath)

def validacion_inicial(df):
    """Validaciones iniciales para entender el estado del dataset."""
    logging.info("--- Validación Inicial ---")
    logging.info(f"Tamaño csv original: {df.shape}")
    
    # Detección de duplicados
    duplicados = df.duplicated().sum()
    logging.info(f"Duplicados exactos detectados: {duplicados}")
    
    # Detección de nulos o strings vacíos aparentes
    # Reemplazamos temporalmente strings vacíos por NaN para contarlos en la inspección
    df_temporal = df.replace(r'^\s*$', np.nan, regex=True)
    logging.info(f"Valores nulos/vacíos por columna:\n{df_temporal.isnull().sum().to_string()}")
    logging.info("-----------------------------------------------")

def limpiar_datos(df):
    """Limpieza general: duplicados, valores nulos y errores comunes/atipicos."""
    df_limpiar = df.copy()
    
    # 1. Tratamiento de duplicados
    df_limpiar = df_limpiar.drop_duplicates()
    logging.info("Duplicados exactos eliminados.")
    
    # 2. Tratamiento de strings vacíos (ej. " ") convertidos a NaN reales
    df_limpiar.replace(r'^\s*$', np.nan, regex=True, inplace=True)
    
    # 3. Detección y tratamiento de atipicos en 'edad' (mayores a 120 o negativos)
    df_limpiar['edad'] = pd.to_numeric(df_limpiar['edad'], errors='coerce')
    atipicos_edad = ((df_limpiar['edad'] > 120) | (df_limpiar['edad'] < 0)).sum()
    df_limpiar.loc[(df_limpiar['edad'] > 120) | (df_limpiar['edad'] < 0), 'edad'] = np.nan
    logging.info(f"Atípicos en 'edad' detectados y convertidos a NaN: {atipicos_edad}")
    
    # 4. Errores comunes en formato de fechas (formatos mixtos)
    # Se fuerza la conversión para que errores insalvables (ej: mes 13) queden como NaT
    df_limpiar['fecha_compra'] = pd.to_datetime(df_limpiar['fecha_compra'], format='mixed', errors='coerce')
    fechas_invalidas = df_limpiar['fecha_compra'].isnull().sum()
    logging.info(f"Fechas inválidas detectadas y convertidas a NaT: {fechas_invalidas}")
    
    return df_limpiar

def transformar_datos(df):
    """Aplicación de transformaciones relevantes al dataset limpio."""
    df_trans = df.copy()
    
    # Transformación 1: Estandarizar y reestructurar categorías de texto
    # Convierte ciudad a Title Case (ej. santiago -> Santiago) y metodo_pago a lowercase
    df_trans['ciudad'] = df_trans['ciudad'].str.title().str.strip()
    df_trans['metodo_pago'] = df_trans['metodo_pago'].str.lower().str.strip()
    logging.info("Transformación 1: Textos estandarizados en 'ciudad' y 'metodo_pago'.")
    
    # Transformación 2: Normalización e Imputación estadística de nulos
    # Manejamos los NaN en 'monto' y 'edad' rellenándolos con la mediana del dataset
    df_trans['monto'] = pd.to_numeric(df_trans['monto'], errors='coerce')
    mediana_monto = df_trans['monto'].median()
    df_trans['monto'] = df_trans['monto'].fillna(mediana_monto)
    
    mediana_edad = df_trans['edad'].median()
    df_trans['edad'] = df_trans['edad'].fillna(mediana_edad)
    logging.info("Transformación 2: Imputación de nulos en 'monto' y 'edad' utilizando la mediana.")
    
    # Transformación 3: Manejo de texto faltante
    # Rellenamos los nombres nulos con el placeholder 'Desconocido'
    df_trans['nombre'] = df_trans['nombre'].fillna('Desconocido')
    logging.info("Transformación 3: Nombres faltantes reemplazados por 'Desconocido'.")
    
    return df_trans

def validacion_post(df):
    """Validaciones posteriores para certificar la integridad."""
    logging.info("--- Validación Posterior ---")
    logging.info(f"Tamaño csv final: {df.shape}")
    logging.info(f"Valores nulos restantes:\n{df.isnull().sum().to_string()}")
    logging.info("-----------------------------------------------")

def main():
    # 1. Cargar archivo
    df = cargar_datos('ventas_sucias.csv')
    
    # 2. Validaciones previas
    validacion_inicial(df)
    
    # 3. Limpieza de Errores y Atípicos
    df_clean = limpiar_datos(df)
    
    # 4. Transformaciones al modelo
    df_trans = transformar_datos(df_clean)
    
    # 5. Validaciones Finales
    validacion_post(df_trans)
    
    # 6. Generación del nuevo dataset
    df_trans.to_csv('ventas_limpias.csv', index=False)
    logging.info("Dataset limpio generado con éxito y guardado en 'ventas_limpias.csv'.")

if __name__ == "__main__":
    main()