# Ejemplos ejecutables de la UD2. Ejecuta: python ejemplos.py

# ---------- Variables, tipos y cadenas ----------
MI_CONSTANTE = 3.14          # "constante" por convención (se puede cambiar igual)
a = 12
b = 30
print(type(a), type(3.5), type('hola'), type(True))
print('Hay ' + str(a) + ' productos')            # concatenar: hay que convertir con str()
print('Hay {} productos por {} euros'.format(a, b))
print(f'Hay {a} productos por {b} euros')        # f-string
print(f'El coste total es {a * b} euros')        # operación dentro de las llaves

# ---------- Operadores ----------
print(8 / 2, 7 // 2, 7 % 2, 2 ** 3)              # 4.0 3 1 8
x = 5
x += 1                                           # no existe x++
print(x)
print(True and False or not False)               # and va antes que or -> True

# ---------- Casting ----------
print(int('2') + 1, float('4.2'), str(14) + '!')
print(bool('False'))                             # True: cualquier texto no vacío es True

# ---------- Funciones ----------
def hola(nombre='Juanito', edad=20):
    # Parámetros con valor por defecto
    return f'Hola {nombre}, tienes {edad} años'

print(hola())
print(hola('Pepito'))
print(hola(edad=30, nombre='Ana'))               # por nombre, en cualquier orden

# ---------- Condicionales y bucles ----------
nota = 7
if nota >= 9:
    print('Sobresaliente')
elif nota >= 5:
    print('Aprobado')
else:
    print('Suspenso')

i = 1
while i < 4:
    print('while', i)
    i += 1

for i in range(2, 10, 2):                        # 2, 4, 6, 8 (el 10 no entra)
    print('range', i)

# ---------- Listas ----------
lista = ['Pepito', 'Juanito', 'Laurita']
print(lista[0], lista[-1], lista[1:3], lista[:2], lista[1:])
lista.append('Anita')                            # al final
lista.insert(1, 'Jorgito')                       # en la posición 1
lista.remove('Pepito')                           # por valor
lista.pop()                                      # quita el último
print(lista, len(lista), 'Laurita' in lista)

# ---------- Tuplas y sets ----------
tupla = ('a', 'b')
temporal = list(tupla)                           # para "modificar" una tupla
temporal.append('c')
tupla = tuple(temporal)
print(tupla)

miset = {'a', 'b', 'a'}                          # el duplicado se ignora
miset.add('c')
print(len(miset))                                # 3

# ---------- Diccionarios ----------
d = {'nombre': 'Pepito', 'edad': 20}
d['peso'] = 70                                   # añadir
d['edad'] = 22                                   # modificar
print(d['nombre'], d.get('altura'))              # get devuelve None si no existe
print(list(d.keys()), list(d.values()))
for clave, valor in d.items():                   # recorrer parejas
    print(clave, '->', valor)
d.pop('peso')
print('peso' in d)                               # False

# ---------- Comprensión de listas ----------
nombres = ['pepito', 'juanito', 'laurita']
con_a = [n for n in nombres if 'a' in n]
cuadrados = [n ** 2 for n in range(1, 6)]
print(con_a, cuadrados)

# ---------- Clases, herencia y __str__ ----------
class Persona:
    def __init__(self, nombre='Pepito', edad=20):
        self.nombre = nombre
        self.edad = edad

    def sumar_anyos(self, anyos):
        self.edad += anyos

    def __str__(self):
        return f'{self.nombre}, {self.edad} años'


class Estudiante(Persona):
    def __init__(self, nombre, edad, escuela):
        super().__init__(nombre, edad)           # primero los atributos del padre
        self.escuela = escuela

    def __str__(self):
        return f'{self.nombre} estudia en {self.escuela}'


pepito = Persona()                               # "constructor vacío" gracias a los valores por defecto
pepito.sumar_anyos(5)
anita = Estudiante('Anita', 22, 'CEI')
print(pepito)
print(anita)
print(isinstance(anita, Persona), isinstance(pepito, Estudiante))   # True False

# ---------- Excepciones ----------
def dividir(x, y):
    if y == 0:
        raise Exception('No se puede dividir entre 0')
    return x / y

try:
    print(dividir(10, 0))
except Exception as ex:
    print(f'Error: {ex}')
else:
    print('Sin errores')
finally:
    print('Fin del ejemplo de excepciones')

# ---------- Type hints (solo informativos) ----------
def saludar(nombre: str) -> str:
    return f'Hola {nombre}'

print(saludar('Ana'))
