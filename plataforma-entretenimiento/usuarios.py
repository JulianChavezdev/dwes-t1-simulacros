# Módulo usuarios: cuentas de la plataforma de entretenimiento

from contenidos import Directo


class Cuenta:
    """Clase padre de todas las cuentas."""

    def __init__(self, nombre_usuario, contrasenya, anyo_nacimiento):
        self.nombre_usuario = nombre_usuario
        self.contrasenya = contrasenya
        self.anyo_nacimiento = anyo_nacimiento

    def contrasenya_segura(self):
        # Segura si tiene más de 10 caracteres
        return len(self.contrasenya) > 10

    def __str__(self):
        return f'@{self.nombre_usuario}'


class Suscriptor(Cuenta):
    """Suscriptor: hereda de Cuenta y añade contenido actual, premium y valoraciones."""

    def __init__(self, nombre_usuario, contrasenya, anyo_nacimiento, contenido_actual, premium, valoraciones):
        super().__init__(nombre_usuario, contrasenya, anyo_nacimiento)
        self.contenido_actual = contenido_actual  # Contenido que está viendo
        self.premium = premium
        self.valoraciones = valoraciones          # diccionario Contenido -> nota

    def puede_ver_contenido(self):
        # Lo no premium lo ve cualquiera; lo premium, solo los suscriptores premium.
        # 'and' se evalúa antes que 'or': (premium y contenido premium) o (contenido no premium)
        return (self.premium and self.contenido_actual.premium) or not self.contenido_actual.premium

    def valorar(self, contenido, puntuacion):
        # El contenido que se valora pasa a ser el contenido actual del suscriptor
        self.contenido_actual = contenido
        # 1. Comprobamos el permiso antes de seguir
        if not self.puede_ver_contenido():
            raise Exception('No tienes permiso para ver este contenido')
        # 2. Comprobamos que la nota está entre 0 y 10
        if puntuacion < 0 or puntuacion > 10:
            raise Exception('La valoración debe estar entre 0 y 10')
        # 3. Guardamos (o modificamos) la nota en el diccionario del suscriptor
        self.valoraciones[contenido] = puntuacion
        # y la añadimos a la lista de valoraciones del contenido
        contenido.valoraciones.append(puntuacion)

    def __str__(self):
        return f'Suscriptor @{self.nombre_usuario}'


class Moderador(Cuenta):
    """Moderador: hereda de Cuenta y añade nivel de acceso y reportes resueltos."""

    def __init__(self, nombre_usuario, contrasenya, anyo_nacimiento, nivel_acceso, reportes_resueltos):
        super().__init__(nombre_usuario, contrasenya, anyo_nacimiento)
        self.nivel_acceso = nivel_acceso
        self.reportes_resueltos = reportes_resueltos

    def cerrar_directo(self, directo):
        # Comprobamos el tipo antes de modificar nada
        if not isinstance(directo, Directo):
            raise Exception('El contenido no es un directo')
        # Cerramos el directo y contamos el reporte
        directo.espectadores_actuales = 0
        self.reportes_resueltos += 1

    def __str__(self):
        return f'Moderador @{self.nombre_usuario} (Nivel {self.nivel_acceso})'
