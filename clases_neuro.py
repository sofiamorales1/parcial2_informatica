class ProcesadorSIATA:
    def __init__(self, filepath):
        self.filepath = filepath
        self.data = None

class ProcesadorEEG:
    def __init__(self, filepath):
        self.filepath = filepath
        self.data = None

class GestorExploracion:
    def __init__(self):
        self.objetos = []
