import os
from clases_neuro import ProcesadorSIATA, ProcesadorEEG, GestorExploracion

def mostrar_menu_principal():
    print("\n" + "="*50)
    print("--- SISTEMA DE EXPLORACIÓN NEUROAMBIENTAL ---")
    print("="*50)
    print("1. Crear y cargar objeto SIATA (.csv)")
    print("2. Crear y cargar objeto EEG (.mat)")
    print("3. Analizar datos SIATA")
    print("4. Analizar datos EEG")
    print("5. Salir")
    return input("Seleccione una opción: ")

def menu_siata(gestor):
    nombre = input("Ingrese el nombre del objeto SIATA a analizar: ")
    obj = gestor.buscar_objeto(nombre)
    if obj is None or not isinstance(obj, ProcesadorSIATA):
        print("Objeto SIATA no válido o no encontrado.")
        return

    def pedir_columna(mensaje):
        if obj.data is not None:
            print(f"\nColumnas disponibles: {list(obj.data.columns)}")
        return input(mensaje)

    while True:
        print("\n--- ANÁLISIS SIATA ---")
        print(f"Objeto actual: {obj.nombre}")
        print("1. Mostrar información básica (info y describe)")
        print("2. Graficar subplots (plot, boxplot, hist) de una columna")
        print("3. Operaciones de columnas (apply, map, suma/resta)")
        print("4. Remuestrear por fecha y graficar")
        print("5. Volver al menú principal")
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            print("\n--- INFORMACIÓN BÁSICA ---")
            obj.mostrar_info()
        elif opcion == '2':
            col = pedir_columna("Ingrese el nombre de la columna a graficar (ej. pm25): ")
            print("\n--- GRAFICANDO SUBPLOTS ---")
            obj.graficar_subplots(col)
        elif opcion == '3':
            print("  a. Apply (Cuadrado)")
            print("  b. Map (Clasificación Alto/Bajo)")
            print("  c. Suma/Resta entre dos columnas")
            sub_op = input("Seleccione sub-opción: ")
            
            if sub_op == 'a':
                col = pedir_columna("Columna para apply: ")
                obj.operacion_apply(col, 'cuadrado')
            elif sub_op == 'b':
                col = pedir_columna("Columna para map: ")
                obj.operacion_map(col)
            elif sub_op == 'c':
                col1 = pedir_columna("Primera columna: ")
                col2 = pedir_columna("Segunda columna: ")
                op = input("Operación (suma/resta): ")
                obj.operar_columnas(col1, col2, op)
        elif opcion == '4':
            col_f = pedir_columna("Columna de fecha (ej. fecha_hora): ")
            col_d = pedir_columna("Columna de datos a remuestrear (ej. pm25): ")
            print("\n--- REMUESTREANDO Y GRAFICANDO ---")
            obj.remuestrear_y_graficar(col_f, col_d)
        elif opcion == '5':
            break
        else:
            print("Opción inválida.")

def menu_eeg(gestor):
    nombre = input("Ingrese el nombre del objeto EEG a analizar: ")
    obj = gestor.buscar_objeto(nombre)
    if obj is None or not isinstance(obj, ProcesadorEEG):
        print("Objeto EEG no válido o no encontrado.")
        return

    while True:
        print("\n--- ANÁLISIS EEG ---")
        print(f"Objeto actual: {obj.nombre}")
        print("1. Sumar 3 canales elegidos y graficar (2D)")
        print("2. Promedio y Desviación Estándar con stem (3D)")
        print("3. Volver al menú principal")
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            try:
                c1 = int(input("Ingrese índice del primer canal: "))
                c2 = int(input("Ingrese índice del segundo canal: "))
                c3 = int(input("Ingrese índice del tercer canal: "))
                min_idx = int(input("Punto mínimo (índice de tiempo): "))
                max_idx = int(input("Punto máximo (índice de tiempo): "))
                print("\n--- SUMANDO CANALES ---")
                obj.sumar_canales_2d([c1, c2, c3], min_idx, max_idx)
            except ValueError:
                print("Por favor ingrese valores numéricos válidos.")
        elif opcion == '2':
            print("\n--- CALCULANDO ESTADÍSTICAS ---")
            obj.estadisticas_3d()
        elif opcion == '3':
            break
        else:
            print("Opción inválida.")

def main():
    gestor = GestorExploracion()

    while True:
        opcion = mostrar_menu_principal()

        if opcion == '1':
            nombre = input("Asigne un nombre a este objeto SIATA: ")
            filepath = input("Ruta del archivo CSV (ej. CalAir_VA_2019.csv): ")
            if os.path.exists(filepath):
                obj = ProcesadorSIATA(nombre, filepath)
                obj.cargar_datos()
                gestor.agregar_objeto(obj)
            else:
                print(f"El archivo {filepath} no existe.")
        
        elif opcion == '2':
            nombre = input("Asigne un nombre a este objeto EEG: ")
            filepath = input("Ruta del archivo MAT (ej. P001_EP_reposo.mat): ")
            if os.path.exists(filepath):
                obj = ProcesadorEEG(nombre, filepath)
                obj.cargar_datos()
                gestor.agregar_objeto(obj)
            else:
                print(f"El archivo {filepath} no existe.")

        elif opcion == '3':
            if len(gestor.objetos) == 0:
                print("Primero debe crear un objeto.")
            else:
                menu_siata(gestor)

        elif opcion == '4':
            if len(gestor.objetos) == 0:
                print("Primero debe crear un objeto.")
            else:
                menu_eeg(gestor)

        elif opcion == '5':
            print("\n--- FIN DE EJECUCIÓN ---")
            break
        else:
            print("Opción inválida, intente de nuevo.")

if __name__ == '__main__':
    main()
