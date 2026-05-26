
#Nombre estudiante: Wennedy Losada Ordoñez
#Grupo: Fundamento de prograamcion (213022)
#Progama: Ingeniera de sistemas 
#Codigo fuente: Autoria propia

# Matriz de inventario: [Código, Nombre, Stock Actual, Stock Mínimo]
inventario = [
    ["A001", "Resma de Papel", 15, 20],
    ["A002", "Caja de Lapiceros", 8, 10],
    ["A003", "Grapadora", 12, 5],
    ["A004", "Corrector Líquido", 3, 15],
    ["A005", "Carpetas Manila", 25, 20]
]

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0
    
def generar_informe_pedidos(matriz_inventario):
    print("\n=== INFORME DE PEDIDOS DE INVENTARIO ===\n")
    
    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        
        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        
        if cantidad_pedir > 0:
            print(f"{nombre}: {cantidad_pedir} unidades")

generar_informe_pedidos(inventario)
