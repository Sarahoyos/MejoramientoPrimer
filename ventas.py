def mostrar_menu():
    print("\n--- SISTEMA DE GESTIÓN DE RESTAURANTE ---")
    print("1. Mostrar todas las ventas")
    print("2. Ordenar ventas por valor (Menor a Mayor)")
    print("3. Buscar venta por ID")
    print("4. Eliminar una venta")
    print("5. Agregar nueva venta")
    print("6. Salir")
    return input("Seleccione una opción: ")

def ventas_resta():
    # Lista inicial de 10 ventas
    ventas = [
        {"idVenta": 1, "nombreCliente": "Ana García", "numeroMesa": 5, "platoPrincipal": "Lomo Saltado", "valorConsumo": 45000, "metodoPago": "EFECTIVO", "estadoPedido": "ENTREGADO"},
        {"idVenta": 2, "nombreCliente": "Luis Pérez", "numeroMesa": 2, "platoPrincipal": "Pasta Carbonara", "valorConsumo": 32000, "metodoPago": "TARJETA", "estadoPedido": "ENTREGADO"},
        {"idVenta": 3, "nombreCliente": "Marta Ruiz", "numeroMesa": 8, "platoPrincipal": "Hamburguesa Gourmet", "valorConsumo": 28500, "metodoPago": "TRANSFERENCIA", "estadoPedido": "PENDIENTE"},
        {"idVenta": 4, "nombreCliente": "Juan Mora", "numeroMesa": 1, "platoPrincipal": "Sushi Roll", "valorConsumo": 55000, "metodoPago": "TARJETA", "estadoPedido": "ENTREGADO"},
        {"idVenta": 5, "nombreCliente": "Sofía Castro", "numeroMesa": 4, "platoPrincipal": "Ensalada César", "valorConsumo": 22000, "metodoPago": "EFECTIVO", "estadoPedido": "ENTREGADO"},
        {"idVenta": 6, "nombreCliente": "Diego Sosa", "numeroMesa": 10, "platoPrincipal": "Pizza Napolitana", "valorConsumo": 38000, "metodoPago": "TRANSFERENCIA", "estadoPedido": "PENDIENTE"},
        {"idVenta": 7, "nombreCliente": "Elena Sanz", "numeroMesa": 3, "platoPrincipal": "Tacos al Pastor", "valorConsumo": 25000, "metodoPago": "EFECTIVO", "estadoPedido": "ENTREGADO"},
        {"idVenta": 8, "nombreCliente": "Oscar León", "numeroMesa": 7, "platoPrincipal": "Ceviche Mixto", "valorConsumo": 48000, "metodoPago": "TARJETA", "estadoPedido": "ENTREGADO"},
        {"idVenta": 9, "nombreCliente": "Lucía Méndez", "numeroMesa": 6, "platoPrincipal": "Risotto de Hongos", "valorConsumo": 41000, "metodoPago": "TRANSFERENCIA", "estadoPedido": "ENTREGADO"},
        {"idVenta": 10, "nombreCliente": "Pablo Vega", "numeroMesa": 9, "platoPrincipal": "Corte de Carne", "valorConsumo": 65000, "metodoPago": "TARJETA", "estadoPedido": "PENDIENTE"}
    ]

    while True:
        opcion = mostrar_menu()

        if opcion == "1":
            print("\n--- LISTA DE VENTAS ---")
            for v in ventas:
                print(f"ID: {v['idVenta']} | Cliente: {v['nombreCliente']} | Total: ${v['valorConsumo']} | Estado: {v['estadoPedido']}")

        elif opcion == "2":
            # Ordenar de menor a mayor usando sorted y una función lambda
            ventas_ordenadas = sorted(ventas, key=lambda x: x['valorConsumo'])
            print("\n--- VENTAS ORDENADAS POR VALOR (MENOR A MAYOR) ---")
            for v in ventas_ordenadas:
                print(f"${v['valorConsumo']} - ID: {v['idVenta']} ({v['platoPrincipal']})")

        elif opcion == "3":
            busqueda = int(input("Ingrese el ID de la venta a buscar: "))
            venta_encontrada = next((v for v in ventas if v["idVenta"] == busqueda), None)
            if venta_encontrada:
                print(f"\nResultado: {venta_encontrada}")
            else:
                print("Venta no encontrada.")

        elif opcion == "4":
            id_eliminar = int(input("Ingrese el ID de la venta a eliminar: "))
            original_count = len(ventas)
            ventas = [v for v in ventas if v["idVenta"] != id_eliminar]
            if len(ventas) < original_count:
                print(f"Venta con ID {id_eliminar} eliminada con éxito.")
            else:
                print("ID no encontrado.")

        elif opcion == "5":
            print("\n--- REGISTRAR NUEVA VENTA ---")
            nueva_venta = {
                "idVenta": int(input("ID: ")),
                "nombreCliente": input("Nombre Cliente: "),
                "numeroMesa": int(input("Número Mesa: ")),
                "platoPrincipal": input("Plato Principal: "),
                "valorConsumo": float(input("Valor Consumo: ")),
                "metodoPago": input("Método (EFECTIVO/TARJETA/TRANSFERENCIA): ").upper(),
                "estadoPedido": input("Estado (ENTREGADO/PENDIENTE): ").upper()
            }
            ventas.append(nueva_venta)
            print("Venta agregada correctamente.")

        elif opcion == "6":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida, intente de nuevo.")

# Ejecutar el programa
if __name__ == "__main__":
    ventas_resta()