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

class ProcesadorEEG:
    def __init__(self, nombre, filepath):
        self.nombre = nombre
        self.filepath = filepath
        self.data = None

    def cargar_datos(self):
        # Aquí se cargará el MAT usando scipy.io más adelante
        pass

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
