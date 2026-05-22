class Producto:
    def __init__(self, codigo, nombre, precio, stock=0):
        self._codigo = codigo
        self._nombre = nombre
        self._precio = precio
        self._stock = stock

    @property
    def codigo(self):
        return self._codigo

    @property
    def nombre(self):
        return self._nombre

    @property
    def precio(self):
        return self._precio

    @property
    def stock(self):
        return self._stock

    def hay_stock(self, cantidad):
        return self._stock >= cantidad

    def modificar_stock(self, cantidad):
        if self._stock + cantidad < 0:
            return False
        self._stock += cantidad
        return True

    def __str__(self):
        return f"{self._codigo} - {self._nombre} - ${self._precio} - Stock: {self._stock}"