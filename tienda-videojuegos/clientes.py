# Módulo clientes: cuentas de los usuarios de la tienda

from productos import Videojuego


class Usuario:
    """Clase padre de todas las cuentas."""

    def __init__(self, nombre_usuario, email, anyo_nacimiento):
        self.nombre_usuario = nombre_usuario
        self.email = email
        self.anyo_nacimiento = anyo_nacimiento

    def calcular_edad(self):
        # Edad que cumple el usuario en 2026
        return 2026 - self.anyo_nacimiento

    def email_valido(self):
        # Recorremos el email apuntando si aparece '@' y si aparece '.'
        arroba = False
        punto = False
        for letra in self.email:
            if letra == "@":
                arroba = True
            if letra == ".":
                punto = True
        # Es válido solo si ha encontrado los dos
        return arroba and punto

    def __str__(self):
        return f'@{self.nombre_usuario}'


class Cliente(Usuario):
    """Cliente: hereda de Usuario y añade socio, carrito y valoraciones."""

    def __init__(self, nombre_usuario, email, anyo_nacimiento, socio, carrito, valoraciones):
        super().__init__(nombre_usuario, email, anyo_nacimiento)
        self.socio = socio
        self.carrito = carrito            # lista de Producto
        self.valoraciones = valoraciones  # diccionario Producto -> nota

    def anyadir_al_carrito(self, producto):
        # Sin stock no se puede añadir
        if not producto.hay_stock():
            raise Exception('No stock')
        # isinstance comprueba si el producto es un Videojuego; solo esos tienen PEGI
        if isinstance(producto, Videojuego) and not producto.apto_para(self.calcular_edad()):
            raise Exception('No apto para jugar este juego')
        # Si todo es correcto, lo añadimos al carrito y restamos una unidad del stock
        self.carrito.append(producto)
        producto.stock -= 1

    def total_carrito(self):
        # Sumamos el precio de cada producto del carrito
        total = 0
        for producto in self.carrito:
            total += producto.precio
        # Los socios tienen un 10 % de descuento
        if self.socio:
            return total - (total * 0.10)
        return total

    def valorar(self, producto, puntuacion):
        # Solo se pueden valorar productos del carrito
        if producto not in self.carrito:
            raise Exception('No hay producto en el carrito')
        # La nota tiene que estar entre 1 y 5
        if puntuacion > 5 or puntuacion < 1:
            raise Exception('Valoracion invalida.')
        # Guardamos en el diccionario del cliente (producto -> nota)
        self.valoraciones[producto] = puntuacion
        # Añadimos la nota a la lista del producto
        producto.valoraciones.append(puntuacion)

    def __str__(self):
        if self.socio:
            return f'Cliente @{self.nombre_usuario} [socio]'
        else:
            return f'Cliente @{self.nombre_usuario}'


class Empleado(Usuario):
    """Empleado: hereda de Usuario y añade puesto e incidencias resueltas."""

    def __init__(self, nombre_usuario, email, anyo_nacimiento, puesto, incidencias_resueltas):
        super().__init__(nombre_usuario, email, anyo_nacimiento)
        self.puesto = puesto
        self.incidencias_resueltas = incidencias_resueltas

    def reponer_stock(self, producto, cantidad):
        # La cantidad a reponer tiene que ser positiva
        if cantidad <= 0:
            raise Exception('error, debe ser mas de 0')
        producto.stock += cantidad

    def retirar_juego(self, videojuego):
        # Comprobamos el tipo antes de modificar nada
        if not isinstance(videojuego, Videojuego):
            raise Exception('no es de tipo videojuego')
        # Retiramos el juego dejando su stock a 0 y contamos la incidencia
        videojuego.stock = 0
        self.incidencias_resueltas += 1

    def __str__(self):
        return f'Empleado @{self.nombre_usuario} ({self.puesto})'
