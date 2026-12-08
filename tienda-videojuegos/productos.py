# Módulo productos: catálogo de la tienda de videojuegos


class Producto:
    """Clase padre de todos los productos de la tienda."""

    def __init__(self, nombre, anyo_lanzamiento, precio, stock, valoraciones):
        self.nombre = nombre
        self.anyo_lanzamiento = anyo_lanzamiento
        self.precio = precio
        self.stock = stock
        self.valoraciones = valoraciones  # lista de números enteros

    def es_reciente(self):
        # True si el producto se lanzó en 2025 o después
        return self.anyo_lanzamiento >= 2025

    def hay_stock(self):
        # True si queda al menos una unidad
        return self.stock > 0

    def calcular_valoracion_media(self):
        # Si no hay valoraciones, la media es 0.0
        if len(self.valoraciones) == 0:
            return 0.0
        # Sumamos todas las notas con un bucle
        total = 0.0
        for v in self.valoraciones:
            total += v
        # Dividimos fuera del bucle, cuando ya están todas sumadas
        return total / len(self.valoraciones)

    def aplicar_descuento(self, porcentaje):
        # Validamos antes de modificar el precio
        if porcentaje <= 0 or porcentaje > 90:
            raise Exception("ERROR: El porcentaje debe ser mayor que 0 y hasta 90.")
        # Guardamos el nuevo precio rebajado
        self.precio = self.precio - (self.precio * (porcentaje / 100))

    def __str__(self):
        return f'[Producto] {self.nombre} ({self.anyo_lanzamiento})'


class Videojuego(Producto):
    """Videojuego: hereda de Producto y añade plataforma, PEGI y multijugador."""

    def __init__(self, nombre, anyo_lanzamiento, precio, stock, valoraciones, plataforma, pegi, multijugador):
        # Los atributos comunes los guarda la clase padre
        super().__init__(nombre, anyo_lanzamiento, precio, stock, valoraciones)
        self.plataforma = plataforma
        self.pegi = pegi
        self.multijugador = multijugador

    def apto_para(self, edad):
        # True si la edad es mayor o igual que el PEGI
        return edad >= self.pegi

    def __str__(self):
        return f'[Videojuego] {self.nombre} para {self.plataforma} (PEGI {self.pegi})'


class Consola(Producto):
    """Consola: hereda de Producto y añade marca, almacenamiento y mandos."""

    def __init__(self, nombre, anyo_lanzamiento, precio, stock, valoraciones, marca, almacenamiento_gb, mandos_incluidos):
        super().__init__(nombre, anyo_lanzamiento, precio, stock, valoraciones)
        self.marca = marca
        self.almacenamiento_gb = almacenamiento_gb
        self.mandos_incluidos = mandos_incluidos

    def es_pack(self):
        # Es un pack si trae 2 mandos o más
        return self.mandos_incluidos >= 2

    def __str__(self):
        return f'[Consola] {self.marca} {self.nombre} - {self.almacenamiento_gb} GB'


class Accesorio(Producto):
    """Accesorio: hereda de Producto y añade consolas compatibles e inalámbrico."""

    def __init__(self, nombre, anyo_lanzamiento, precio, stock, valoraciones, compatible_con, inalambrico):
        super().__init__(nombre, anyo_lanzamiento, precio, stock, valoraciones)
        self.compatible_con = compatible_con  # lista de nombres de consolas
        self.inalambrico = inalambrico

    def es_compatible(self, consola):
        # Recorremos los nombres compatibles buscando el de la consola recibida
        for txt in self.compatible_con:
            if txt == consola.nombre:
                return True
        # Si termina el bucle sin encontrarla, no es compatible
        return False

    def __str__(self):
        return f'[Accesorio] {self.nombre} ({self.calcular_valoracion_media()}/5)'
