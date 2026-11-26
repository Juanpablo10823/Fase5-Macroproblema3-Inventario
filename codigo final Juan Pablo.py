# Nombre del estudiante: Juan Pablo Rodriguez Torres
# Grupo: 213022_1071
# Programa: Ingenieria de sistemas 
# Codigo fuente: Autoridad Propia
# Función para calcular la cantidad que se debe pedir
def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# Matriz de inventario
# Cada artículo contiene:
# Código, Nombre, Stock actual y Stock mínimo requerido

inventario = [
    ["A001", "Teclado", 5, 15],
    ["A002", "Mouse", 20, 10],
    ["A003", "Monitor", 3, 8],
    ["A004", "Impresora", 2, 6],
    ["A005", "Memoria USB", 4, 20]
]


# Programa principal
def main():

    print("==============================================")
    print("       SISTEMA DE CONTROL DE INVENTARIO")
    print("==============================================")

    print("\nREPORTE DE REABASTECIMIENTO")
    print("----------------------------------------------")

    # Recorrer la matriz de inventario
    for articulo in inventario:

        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        # Calcular cantidad que se debe solicitar
        cantidad_pedir = calcular_cantidad_pedir(
            stock_actual,
            stock_minimo
        )

        # Mostrar información del artículo
        print("\nCódigo:", codigo)
        print("Artículo:", nombre)
        print("Stock actual:", stock_actual)
        print("Stock mínimo requerido:", stock_minimo)

        if cantidad_pedir > 0:
            print("Cantidad que se debe pedir:", cantidad_pedir)
        else:
            print("Cantidad que se debe pedir: 0")
            print("El inventario es suficiente.")

    print("\n==============================================")
    print("       FIN DEL REPORTE DE INVENTARIO")
    print("==============================================")


# Ejecutar el programa
if __name__ == "__main__":
    main()