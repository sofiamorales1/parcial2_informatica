import pandas as pd
import matplotlib.pyplot as plt

class ProcesadorSIATA:
    def __init__(self, nombre, filepath):
        self.nombre = nombre
        self.filepath = filepath
        self.data = None

    def cargar_datos(self):
        try:
            self.data = pd.read_csv(self.filepath)
            print(f"Datos de {self.filepath} cargados exitosamente.")
        except Exception as e:
            print(f"Error al cargar archivo CSV: {e}")

    def mostrar_info(self):
        if self.data is not None:
            print("\n--- Información Básica ---")
            print(self.data.info())
            print("\n--- Descripción Estadística ---")
            print(self.data.describe())
        else:
            print("Primero debe cargar los datos.")

    def graficar_subplots(self, columna):
        if self.data is not None and columna in self.data.columns:
            fig, axs = plt.subplots(1, 3, figsize=(15, 5))
            
            # Plot
            axs[0].plot(self.data[columna])
            axs[0].set_title(f"Plot de {columna}")
            axs[0].set_xlabel("Índice")
            axs[0].set_ylabel("Valor")
            
            # Boxplot
            axs[1].boxplot(self.data[columna].dropna())
            axs[1].set_title(f"Boxplot de {columna}")
            axs[1].set_ylabel("Valor")
            
            # Histograma
            axs[2].hist(self.data[columna].dropna(), bins=20)
            axs[2].set_title(f"Histograma de {columna}")
            axs[2].set_xlabel("Valor")
            axs[2].set_ylabel("Frecuencia")
            
            plt.tight_layout()
            plt.savefig(f"Subplots_{columna}_{self.nombre}.jpg")
            plt.show()
            print(f"Gráficos guardados como Subplots_{columna}_{self.nombre}.jpg")
        else:
            print(f"La columna '{columna}' no existe o los datos no están cargados.")

    def operacion_apply(self, columna, operacion='cuadrado'):
        if self.data is not None and columna in self.data.columns:
            if operacion == 'cuadrado':
                res = self.data[columna].apply(lambda x: x**2)
                print(f"Operación APPLY (cuadrado) aplicada a {columna}:\n", res.head())
                return res
        else:
            print("Datos no cargados o columna no válida.")

    def operacion_map(self, columna):
        if self.data is not None and columna in self.data.columns:
            # Ejemplo de map: convertir a string o hacer una clasificación básica
            res = self.data[columna].map(lambda x: "Alto" if x > self.data[columna].mean() else "Bajo")
            print(f"Operación MAP (Clasificación Alto/Bajo según media) aplicada a {columna}:\n", res.head())
            return res
        else:
            print("Datos no cargados o columna no válida.")

    def operar_columnas(self, col1, col2, operacion='suma'):
        if self.data is not None and col1 in self.data.columns and col2 in self.data.columns:
            if operacion == 'suma':
                res = self.data[col1] + self.data[col2]
                print(f"Suma de {col1} y {col2}:\n", res.head())
            elif operacion == 'resta':
                res = self.data[col1] - self.data[col2]
                print(f"Resta de {col1} y {col2}:\n", res.head())
            return res
        else:
            print("Datos no cargados o columnas no válidas.")

    def remuestrear_y_graficar(self, columna_fecha='fecha_hora', columna_datos='pm25'):
        if self.data is not None and columna_fecha in self.data.columns and columna_datos in self.data.columns:
            # Convertir a datetime y poner de índice
            self.data[columna_fecha] = pd.to_datetime(self.data[columna_fecha])
            df_indexado = self.data.set_index(columna_fecha)
            
            # Remuestrear
            try:
                diario = df_indexado[columna_datos].resample('D').mean()
                mensual = df_indexado[columna_datos].resample('ME').mean() # 'ME' para mes final en pandas nuevos, o 'M'
                trimestral = df_indexado[columna_datos].resample('QE').mean()
                
                fig, axs = plt.subplots(3, 1, figsize=(10, 10))
                
                axs[0].plot(diario.index, diario.values)
                axs[0].set_title(f"Remuestreo Diario - {columna_datos}")
                axs[0].set_ylabel("Valor Promedio")
                
                axs[1].plot(mensual.index, mensual.values)
                axs[1].set_title(f"Remuestreo Mensual - {columna_datos}")
                axs[1].set_ylabel("Valor Promedio")
                
                axs[2].plot(trimestral.index, trimestral.values)
                axs[2].set_title(f"Remuestreo Trimestral - {columna_datos}")
                axs[2].set_ylabel("Valor Promedio")
                axs[2].set_xlabel("Fecha")
                
                plt.tight_layout()
                plt.savefig(f"Remuestreo_{self.nombre}.jpg")
                plt.show()
                print(f"Gráficos de remuestreo guardados como Remuestreo_{self.nombre}.jpg")
            except Exception as e:
                print(f"Error al remuestrear: {e}")
        else:
            print("Datos no cargados o columnas no válidas para fecha/datos.")

import scipy.io as sio
import numpy as np

class ProcesadorEEG:
    def __init__(self, nombre, filepath):
        self.nombre = nombre
        self.filepath = filepath
        self.data_3d = None
        self.data_2d = None
        self.keys = []

    def cargar_datos(self):
        try:
            info = sio.whosmat(self.filepath)
            print(f"Llaves en {self.filepath}: {info}")
            if len(info) > 0:
                key_name = info[0][0]
                self.keys = [i[0] for i in info]
                mat = sio.loadmat(self.filepath)
                self.data_3d = mat[key_name]
                print(f"Datos '{key_name}' cargados con forma: {self.data_3d.shape}")
            else:
                print("No se encontraron variables en el archivo MAT.")
        except Exception as e:
            print(f"Error al cargar archivo MAT: {e}")

    def sumar_canales_2d(self, canales, min_idx, max_idx):
        if self.data_3d is not None:
            # Convertir a 2D (concatenando los trials, asumiendo forma: canales, muestras, trials)
            canales_totales, muestras, trials = self.data_3d.shape
            self.data_2d = np.reshape(self.data_3d, (canales_totales, muestras * trials), order='F')
            
            # Extraer sección
            if max_idx > self.data_2d.shape[1]:
                max_idx = self.data_2d.shape[1]
            
            tiempo = np.arange(min_idx, max_idx) / 1000.0  # Frecuencia 1kHz
            
            fig, axs = plt.subplots(2, 1, figsize=(10, 8))
            
            suma = np.zeros(max_idx - min_idx)
            for c in canales:
                if c < canales_totales:
                    senal = self.data_2d[c, min_idx:max_idx]
                    axs[0].plot(tiempo, senal, label=f"Canal {c}")
                    suma += senal
                else:
                    print(f"Canal {c} no existe. Máximo es {canales_totales-1}")
                    
            axs[0].set_title("Canales Seleccionados")
            axs[0].set_ylabel("Amplitud (µV)")
            axs[0].set_xlabel("Tiempo (s)")
            axs[0].legend()
            
            axs[1].plot(tiempo, suma, color='r', label="Suma de canales")
            axs[1].set_title("Resultado de la Suma")
            axs[1].set_ylabel("Amplitud (µV)")
            axs[1].set_xlabel("Tiempo (s)")
            axs[1].legend()
            
            plt.tight_layout()
            plt.savefig(f"Suma_EEG_{self.nombre}.png")
            plt.show()
            print(f"Gráfico guardado como Suma_EEG_{self.nombre}.png")
        else:
            print("Datos EEG no cargados.")

    def estadisticas_3d(self, eje=2):
        if self.data_3d is not None:
            # Promedio y desviación estándar a lo largo de un eje (ej. 2 para promediar trials)
            # Para hacer un stem plot útil, colapsemos todo menos los canales para ver un resumen por canal
            # Pero el requerimiento dice "a lo largo de un eje".
            # Haremos el promedio a lo largo de los trials (eje 2) y muestras (eje 1), dejando 1 valor por canal.
            
            promedio_canal = np.mean(self.data_3d, axis=(1,2))
            std_canal = np.std(self.data_3d, axis=(1,2))
            
            canales_x = np.arange(len(promedio_canal))
            
            fig, axs = plt.subplots(1, 2, figsize=(12, 5))
            
            axs[0].stem(canales_x, promedio_canal)
            axs[0].set_title("Promedio por Canal (Matriz 3D)")
            axs[0].set_xlabel("Canal")
            axs[0].set_ylabel("Amplitud (µV)")
            
            axs[1].stem(canales_x, std_canal)
            axs[1].set_title("Desviación Estándar por Canal")
            axs[1].set_xlabel("Canal")
            axs[1].set_ylabel("Desviación (µV)")
            
            plt.tight_layout()
            plt.show()
        else:
            print("Datos EEG no cargados.")

class GestorExploracion:
    def __init__(self):
        self.objetos = []

    def agregar_objeto(self, obj):
        self.objetos.append(obj)
        print(f"Objeto '{obj.nombre}' agregado con éxito.")

    def buscar_objeto(self, nombre):
        for obj in self.objetos:
            if obj.nombre == nombre:
                return obj
        print(f"No se encontró ningún objeto con el nombre '{nombre}'.")
        return None
