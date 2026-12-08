# Módulo main: prueba de la tienda de videojuegos

from productos import Videojuego, Consola, Accesorio
from clientes import Cliente, Empleado

# 1. Un producto de cada tipo
v = Videojuego("Valorant", 2018, 0, 9999, [5], "pc", 18, True)
c = Consola("Xbox one", 2013, 450, 4, [1], "Xbox", 500, 2)
a = Accesorio("Mando", 2020, 25, 40, [3], ["Xbox one"], True)

# 2. Dos clientes (uno no socio y otro socio) y un empleado
cliente1 = Cliente("Capi", "julicgavez@hot.com", 2001, False, [], {})
cliente2 = Cliente("Nata", "nata@hot.com", 2025, True, [], {})
e = Empleado("empleado1", "empl@hot.com", 1995, "jefe", 533)

# 3. Añadir al carrito con try/except (el de Nata falla porque no tiene edad)
try:
    cliente1.anyadir_al_carrito(v)
    print(f'{cliente1} añade {v}')
except Exception as ex:
    print(f'error: {ex}')

try:
    cliente2.anyadir_al_carrito(v)
    print(f'{cliente2} añade {v}')
except Exception as ex:
    print(f'error: {ex}')

# 4. El cliente valora el juego y el empleado lo retira
cliente1.valorar(v, 4)
e.retirar_juego(v)
print(f'{e} lleva {e.incidencias_resueltas} incidencias resueltas')

# 5. Estadísticas de los 3 productos con bucles
productos = [v, c, a]

# Stock total
stock_total = 0
for p in productos:
    stock_total += p.stock
print(f'stock total: {stock_total}')

# Mejor y peor valorado: empezamos con el primero y lo cambiamos si encontramos uno mejor o peor
mejor = productos[0]
peor = productos[0]
for p in productos:
    if p.calcular_valoracion_media() > mejor.calcular_valoracion_media():
        mejor = p
    if p.calcular_valoracion_media() < peor.calcular_valoracion_media():
        peor = p

print(f'mejor valorado: {mejor}')
print(f'peor valorado: {peor}')
