# Módulo contenidos: catálogo de la plataforma de entretenimiento


class Contenido:
    """Clase padre de todos los contenidos multimedia."""

    def __init__(self, titulo, anyo_lanzamiento, duracion_minutos, premium, valoraciones):
        self.titulo = titulo
        self.anyo_lanzamiento = anyo_lanzamiento
        self.duracion_minutos = duracion_minutos
        self.premium = premium
        self.valoraciones = valoraciones  # lista de números enteros

    def es_novedad(self):
        # True si se lanzó en 2025 o en 2026
        return self.anyo_lanzamiento == 2025 or self.anyo_lanzamiento == 2026

    def calcular_puntuacion_media(self):
        # Si no hay valoraciones, la media es 0.0
        if len(self.valoraciones) == 0:
            return 0.0
        # Sumamos todas las valoraciones con un bucle
        total = 0
        for v in self.valoraciones:
            total += v
        # La división / siempre devuelve decimales
        return total / len(self.valoraciones)

    def __str__(self):
        return f'[Contenido] {self.titulo} ({self.anyo_lanzamiento})'


class Pelicula(Contenido):
    """Película: hereda de Contenido y añade director, género y reparto."""

    def __init__(self, titulo, anyo_lanzamiento, duracion_minutos, premium, valoraciones, director, genero, reparto):
        # Los atributos comunes los guarda la clase padre
        super().__init__(titulo, anyo_lanzamiento, duracion_minutos, premium, valoraciones)
        self.director = director
        self.genero = genero
        self.reparto = reparto  # lista de nombres de actores

    def participa_actor(self, nombre_actor):
        # True si el actor está en la lista del reparto
        return nombre_actor in self.reparto

    def __str__(self):
        return f'[Pelicula] {self.titulo}, dirigida por {self.director} ({self.calcular_puntuacion_media()}/10)'


class Serie(Contenido):
    """Serie: hereda de Contenido y añade temporadas, episodios y emisión."""

    def __init__(self, titulo, anyo_lanzamiento, duracion_minutos, premium, valoraciones, num_temporadas, episodios_por_temporada, en_emision):
        super().__init__(titulo, anyo_lanzamiento, duracion_minutos, premium, valoraciones)
        self.num_temporadas = num_temporadas
        self.episodios_por_temporada = episodios_por_temporada
        self.en_emision = en_emision

    def get_total_episodios(self):
        # Total = temporadas x episodios por temporada
        return self.num_temporadas * self.episodios_por_temporada

    def __str__(self):
        return f'[Serie] {self.titulo} - {self.num_temporadas} temporadas'


class Podcast(Contenido):
    """Podcast: hereda de Contenido y añade presentador, temática e invitados."""

    def __init__(self, titulo, anyo_lanzamiento, duracion_minutos, premium, valoraciones, presentador, tematica, num_invitados):
        super().__init__(titulo, anyo_lanzamiento, duracion_minutos, premium, valoraciones)
        self.presentador = presentador
        self.tematica = tematica
        self.num_invitados = num_invitados

    def tiene_tertulia(self):
        # Hay tertulia si hay más de 2 invitados
        return self.num_invitados > 2

    def __str__(self):
        return f'[Podcast] {self.titulo}, con {self.presentador}'


class Directo(Contenido):
    """Directo: hereda de Contenido y añade streamer, espectadores y categoría."""

    def __init__(self, titulo, anyo_lanzamiento, duracion_minutos, premium, valoraciones, streamer, espectadores_actuales, categoria):
        super().__init__(titulo, anyo_lanzamiento, duracion_minutos, premium, valoraciones)
        self.streamer = streamer
        self.espectadores_actuales = espectadores_actuales
        self.categoria = categoria

    def es_viral(self):
        # Es viral si tiene más de 10000 espectadores
        return self.espectadores_actuales > 10000

    def __str__(self):
        return f'[Directo] {self.titulo}, por {self.streamer} ({self.espectadores_actuales} espectadores)'
