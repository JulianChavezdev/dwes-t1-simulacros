# Módulo main: prueba de la plataforma de entretenimiento

from contenidos import Pelicula, Serie, Podcast, Directo
from usuarios import Moderador, Suscriptor

# a) Un contenido de cada tipo
p = Pelicula('Bransonverse', 2026, 140, True, [1], 'Daniel Pavón', 'Documental', ['Branson', 'Brenda'])
s = Serie('Juego der Gorfo', 2009, 23, True, [9], 7, 24, True)
pc = Podcast('La secretaría', 2012, 40, False, [7], 'Asunción', 'Reality', 3)
d = Directo('Las aventuras de Capi', 2026, 380000, True, [9], 'Capi', 10001, 'Just Chatting')

# b) Tres suscriptores
s1 = Suscriptor('mito', 'mitocondria', 2005, d, True, {d: 9})
s2 = Suscriptor('ronron', 'minnie1.80cm', 2001, pc, False, {p: 6})
s3 = Suscriptor('brandon', 'genai', 1998, s, True, {p: 1})

# c) Un moderador que cierra el directo
m = Moderador('terry', 'tatogorfo', 2006, 1, 48)
m.cerrar_directo(d)

# d) Estadísticas de los 4 contenidos con bucles
contenidos = [p, s, pc, d]

# Duración total
duracion_total = 0
for c in contenidos:
    duracion_total += c.duracion_minutos
print(f'Duración total: {duracion_total}')

# Mejor y peor puntuación media: empezamos con el primero y lo cambiamos si encontramos uno mejor o peor
mejor_puntuacion = contenidos[0]
peor_puntuacion = contenidos[0]
for c in contenidos:
    if c.calcular_puntuacion_media() > mejor_puntuacion.calcular_puntuacion_media():
        mejor_puntuacion = c
    if c.calcular_puntuacion_media() < peor_puntuacion.calcular_puntuacion_media():
        peor_puntuacion = c
print(f'Mejor puntuado: {mejor_puntuacion}')
print(f'Peor puntuado: {peor_puntuacion}')
