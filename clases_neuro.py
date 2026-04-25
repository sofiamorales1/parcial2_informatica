class ProcesadorSIATA:
    def __init__(self, nombre, filepath):
        self.nombre = nombre
        self.filepath = filepath
        self.data = None

    def cargar_datos(self):
        # Aquí se cargará el CSV usando pandas más adelante
        pass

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
