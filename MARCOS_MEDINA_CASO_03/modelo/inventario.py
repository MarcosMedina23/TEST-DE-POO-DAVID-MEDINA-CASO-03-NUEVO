from modelo.producto import Producto

class Inventario:
    def __init__(self):
        self._productos = []

    def agregar_producto(self, producto):
        if self.buscar_producto(producto.codigo):
            return False
        self._productos.append(producto)
        return True

    def buscar_producto(self, codigo):
        for producto in self._productos:
            if producto.codigo == codigo:
                return producto
        return None

    def actualizar_stock(self, codigo, cantidad):
        producto = self.buscar_producto(codigo)
        if not producto:
            return False
        return producto.modificar_stock(cantidad)

    def consultar_stock(self, codigo):
        producto = self.buscar_producto(codigo)
        if not producto:
            return -1
        return producto.stock

    def listar_productos(self):
        return self._productos.copy()

    def size(self):
        return len(self._productos)

    def esta_vacio(self):
        return len(self._productos) == 0

    def __str__(self):
        if self.esta_vacio():
            return "Inventario vacio"
        resultado = "=== INVENTARIO ===\n"
        for p in self._productos:
            resultado += f"  {p}\n"
        return resultado