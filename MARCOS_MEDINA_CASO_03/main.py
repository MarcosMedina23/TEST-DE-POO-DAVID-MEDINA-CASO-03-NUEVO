from modelo.producto import Producto
from modelo.inventario import Inventario

def main():
    inventario = Inventario()

    print("=" * 50)
    print("CASO 03 - INVENTARIO TIENDA ESCOLAR")
    print("=" * 50)

    # 1. Agregar 3 productos
    print("\n[1] Agregando 3 productos:\n")
    p1 = Producto("001", "Cuaderno", 2.50, 50)
    p2 = Producto("002", "Lapiz", 0.50, 100)
    p3 = Producto("003", "Borrador", 0.75, 30)

    inventario.agregar_producto(p1)
    print(f"  + {p1}")
    inventario.agregar_producto(p2)
    print(f"  + {p2}")
    inventario.agregar_producto(p3)
    print(f"  + {p3}")

    # 2. Aumentar stock de uno
    print("\n[2] Aumentar stock (Cuaderno +25):")
    inventario.actualizar_stock("001", 25)
    print(f"  Nuevo stock: {inventario.consultar_stock('001')}")

    # 3. Reducir stock de otro
    print("\n[3] Reducir stock (Lapiz -15):")
    inventario.actualizar_stock("002", -15)
    print(f"  Nuevo stock: {inventario.consultar_stock('002')}")

    # 4. Mostrar stock final de un producto
    print("\n[4] Stock final de Borrador:")
    print(f"  Stock: {inventario.consultar_stock('003')}")

    print(f"\n{inventario}")

    # Validacion extra (evitar stock negativo)
    print("\n[VALIDACION] Intentar vender 100 borradores:")
    if not inventario.actualizar_stock("003", -100):
        print("  ERROR: Stock insuficiente")
        print(f"  Stock actual: {inventario.consultar_stock('003')}")

    print("\n" + "=" * 50)
    print("FIN DEL PROGRAMA")
    print("=" * 50)

if __name__ == "__main__":
    main()