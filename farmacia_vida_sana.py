# Semana 2 - Taller práctico experimental
# Tema: Mi primer modelo orientado a objetos en Python
# Proyecto: Farmacia Vida Sana

class Producto:

    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def mostrar_informacion(self):
        print(self.nombre, "- Precio: $", self.precio, "- Stock:", self.stock)

    def vender(self, cantidad):
        if cantidad > 0 and cantidad <= self.stock:
            self.stock -= cantidad
            print("Venta realizada:", self.nombre, "| Stock restante:", self.stock)
        else:
            print("Stock insuficiente:", self.nombre)


# Creación de objetos
producto1 = Producto("Curitas", 1.50, 30)
producto2 = Producto("Algodón", 2.00, 20)
producto3 = Producto("Alcohol", 3.00, 15)
producto4 = Producto("Mascarillas", 0.50, 50)
producto5 = Producto("Gasas", 1.25, 25)
producto6 = Producto("Termómetro", 5.00, 8)

productos = [producto1, producto2, producto3, producto4, producto5, producto6]

# Mostrar inventario
print("===== FARMACIA VIDA SANA =====")
print("\n===== INVENTARIO =====")

for producto in productos:
    producto.mostrar_informacion()

# Simulación de ventas
print("\n===== VENTAS =====")

producto1.vender(2)
producto2.vender(3)
producto3.vender(1)
producto4.vender(5)
producto5.vender(2)
producto6.vender(1)

# Inventario actualizado
print("\n===== STOCK ACTUALIZADO =====")

for producto in productos:
    producto.mostrar_informacion()