# Apuntes UD2 — Empezando con Python

Resumen de lo más importante de la UD2 para el examen, comparado con Java. Todos los ejemplos se pueden ejecutar en [`ejemplos.py`](ejemplos.py) con `python ejemplos.py`.

## Java → Python de un vistazo

| Java | Python |
| --- | --- |
| `{ }` para los bloques | **Indentación** (4 espacios) después de `:` |
| `;` al final | No hace falta |
| `int a = 2;` | `a = 2` (tipado dinámico) |
| `null` | `None` |
| `true` / `false` | `True` / `False` (mayúscula) |
| `final` | No existe; por convención `MI_CONSTANTE = 3.14` |
| `this` | `self` (siempre primer parámetro de los métodos) |
| `new Persona()` | `Persona()` |
| `toString()` | `__str__(self)` |
| `class B extends A` | `class B(A):` |
| `else if` | `elif` |
| `&&`, `\|\|`, `!` | `and`, `or`, `not` |
| `i++` | No existe: `i += 1` |
| `for (int i = 0; i < 6; i++)` | `for i in range(6):` |
| `do-while`, `switch` | No existen |
| `try / catch` | `try / except` |
| `throw new Exception()` | `raise Exception()` |
| Varios constructores | Uno solo, con valores por defecto |
| `private` | No existe; por convención `_atributo` |

## Lo básico

- **Tipado dinámico pero fuerte:** no declaras tipos, pero no puedes mezclar tipos. `'Hay ' + 12` da error: usa `str(12)` o un f-string.
- **Nombres en `snake_case`:** `anyo_nacimiento`, sin ñ ni tildes. Las clases van en `PascalCase`.
- Una variable tiene que tener valor al crearla. Si no tiene, usa `None`.
- **Tipos:** `int`, `float`, `str`, `bool`. Para saber el tipo: `type(x)`.
- **Comentarios:** `#`. Las `'''triples comillas'''` no son comentarios, son un texto que se pierde.

## Cadenas

```python
f'Hay {a} productos por {b} euros'      # f-string: la más cómoda
f'Total: {a * b} euros'                 # admite operaciones dentro
'Hay {} productos'.format(a)            # format: el orden importa
'Hay ' + str(a) + ' productos'          # concatenar: hay que convertir con str()
```

## Operadores

| Operador | Significado | Ojo |
| --- | --- | --- |
| `/` | División decimal | `8 / 2` da `4.0`, siempre float |
| `//` | División entera | Trunca: `7 // 2` da `3` |
| `%` | Resto | `7 % 2` da `1` |
| `**` | Potencia | `2 ** 3` da `8` |
| `+=`, `-=`, `*=`… | Asignación | Sustituyen a `++` y `--` |
| `and`, `or`, `not` | Lógicos | `and` se evalúa antes que `or` |

**Casting:** `int('2')`, `float('4.2')`, `str(14)`, `bool(...)`. Cuidado: `bool('False')` da `True`, porque cualquier texto no vacío es `True`.

## Funciones

```python
def hola(nombre='Juanito'):        # valor por defecto
    return f'Hola {nombre}'

hola()                             # 'Hola Juanito'
hola('Pepito')                     # 'Hola Pepito'
hola(nombre='Ana')                 # por nombre: el orden da igual
```

- Hay que **definir la función antes de llamarla**.
- El `return` es opcional. Si no hay, devuelve `None`.

## Condicionales y bucles

```python
if a > 8:                 # sin paréntesis
    ...
elif a > 2:
    ...
else:
    ...

while i < 6:
    i += 1

for x in lista:           # for-each
    ...

for i in range(6):        # 0, 1, 2, 3, 4, 5
for i in range(2, 6):     # 2, 3, 4, 5
for i in range(2, 10, 2): # 2, 4, 6, 8
```

`range(inicio, fin, paso)`: el **fin no se incluye**.

## Colecciones

| Tipo | Sintaxis | ¿Ordenada? | ¿Modificable? | ¿Duplicados? |
| --- | --- | --- | --- | --- |
| Lista | `[1, 2, 3]` | Sí | Sí | Sí |
| Tupla | `(1, 2, 3)` | Sí | **No** | Sí |
| Set | `{1, 2, 3}` | **No** (sin índice) | Sí | **No** |
| Diccionario | `{'clave': valor}` | Sí | Sí | Claves no |

**Listas**

```python
lista[0]          # primero
lista[-1]         # último
lista[1:3]        # posiciones 1 y 2 (el 3 no entra)
lista[:3]         # 0, 1, 2
lista[1:]         # del 1 al final
'x' in lista      # ¿está?
lista.append(x)   # añade al final
lista.insert(2, x)# añade en la posición 2
lista.remove(x)   # borra ese elemento
lista.pop(2)      # borra la posición 2
lista.pop()       # borra el último
len(lista)        # tamaño
```

**Tuplas:** se leen igual que las listas pero no se pueden cambiar. Para modificarlas: `list(tupla)`, cambias y `tuple(lista)`.

**Sets:** `miset.add(x)`, `miset.remove(x)`. Los duplicados se ignoran.

**Diccionarios**

```python
d = {'nombre': 'Pepito', 'edad': 20}
d['edad']             # leer (error si no existe)
d.get('edad')         # leer (None si no existe)
d['peso'] = 70        # añadir
d['edad'] = 22        # modificar (sobrescribe)
d.pop('edad')         # borrar una clave
'nombre' in d         # ¿existe la clave?
d.keys(), d.values(), d.items()   # claves, valores, parejas
```

En el examen las claves pueden ser **objetos**: `self.valoraciones[producto] = 4`.

## Comprensión de listas

Un bucle con filtro en una sola línea:

```python
# Con bucle
con_a = []
for n in nombres:
    if 'a' in n:
        con_a.append(n)

# Igual, en una línea
con_a = [n for n in nombres if 'a' in n]
cuadrados = [x ** 2 for x in range(1, 11)]
```

Forma general: `[expresión for elemento in colección if condición]`. Si te lías, escribe primero el bucle normal.

## Clases, herencia y `__str__`

```python
class Persona:
    def __init__(self, nombre='Pepito', edad=20):   # un solo constructor
        self.nombre = nombre
        self.edad = edad

    def sumar_anyos(self, anyos):                   # self siempre primero
        self.edad += anyos

    def __str__(self):                              # lo que sale con print()
        return f'{self.nombre}, {self.edad} años'


class Estudiante(Persona):                          # herencia
    def __init__(self, nombre, edad, escuela):
        super().__init__(nombre, edad)              # primero el padre
        self.escuela = escuela                      # luego lo propio
```

- Los atributos se crean **dentro del `__init__`**.
- Todos los métodos van **4 espacios dentro de la clase**.
- Dentro de un método, los atributos siempre se escriben con `self.`.

## Excepciones

```python
if x < 0:
    raise Exception('No puede ser negativo')    # lanzar

try:
    ...
except Exception as ex:      # capturar (no uses 'e' si ya tienes otra variable e)
    print(f'Error: {ex}')
else:
    print('No hubo error')
finally:
    print('Se ejecuta siempre')
```

## Módulos

Un módulo es cualquier archivo `.py`.

```python
import persona                    # todo el módulo
pepito = persona.Persona()

from persona import Persona       # solo lo que necesitas (lo que se usa en el examen)
from productos import Videojuego, Consola
```

Ejecuta siempre desde la carpeta del proyecto, o los imports fallan.

## Type hints

Son opcionales y solo sirven de ayuda al IDE. Python **no** los comprueba.

```python
edad: int = 20
def hola(nombre: str) -> str:
    return f'Hola {nombre}'
```

## Entornos virtuales

```bash
python -m venv .venv            # crear
source .venv/bin/activate       # activar (Linux/Mac)
.venv\Scripts\activate          # activar (Windows)
```

La carpeta `.venv` nunca se sube a Git. Según el sistema, el comando puede ser `python`, `python3` o `py`.
