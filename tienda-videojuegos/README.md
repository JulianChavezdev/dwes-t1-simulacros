# Simulacro DWES T1 — Tienda de videojuegos

Simulacro del examen del tema 1 de **Desarrollo Web en Entorno Servidor** (DAW): programación orientada a objetos en Python.

Una tienda de videojuegos necesita una aplicación para gestionar su catálogo de productos (videojuegos, consolas y accesorios) y las cuentas de sus usuarios.

## Cómo ejecutarlo

```bash
python main.py
```

Ejecútalo desde la carpeta del proyecto para que funcionen los imports.

## Estructura

| Archivo | Contenido |
| --- | --- |
| `productos.py` | `Producto` y sus hijas `Videojuego`, `Consola` y `Accesorio` |
| `clientes.py` | `Usuario` y sus hijas `Cliente` y `Empleado` |
| `main.py` | Creación de objetos, pruebas con `try/except` y estadísticas con bucles |

## Enunciado

### 1. Módulo productos

**Producto**
- Atributos: `nombre`, `anyo_lanzamiento`, `precio`, `stock`, `valoraciones` (lista de enteros)
- `es_reciente()`: True si se lanzó en 2025 o después
- `hay_stock()`: True si el stock es mayor que 0
- `calcular_valoracion_media()`: media de las valoraciones; 0.0 si la lista está vacía
- `aplicar_descuento(porcentaje)`: Exception si es ≤ 0 o > 90; si no, rebaja el precio
- `__str__()`: `[Producto] <nombre> (<anyo_lanzamiento>)`

**Videojuego (hereda de Producto)**
- Atributos: `plataforma`, `pegi`, `multijugador`
- `apto_para(edad)`: True si la edad es mayor o igual que el PEGI
- `__str__()`: `[Videojuego] <nombre> para <plataforma> (PEGI <pegi>)`

**Consola (hereda de Producto)**
- Atributos: `marca`, `almacenamiento_gb`, `mandos_incluidos`
- `es_pack()`: True si incluye 2 mandos o más
- `__str__()`: `[Consola] <marca> <nombre> - <almacenamiento_gb> GB`

**Accesorio (hereda de Producto)**
- Atributos: `compatible_con` (lista de nombres de consolas), `inalambrico`
- `es_compatible(consola)`: True si el nombre de la consola está en `compatible_con`
- `__str__()`: `[Accesorio] <nombre> (<valoración media>/5)`

### 2. Módulo clientes

**Usuario**
- Atributos: `nombre_usuario`, `email`, `anyo_nacimiento`
- `calcular_edad()`: edad en 2026
- `email_valido()`: True si el email contiene `@` y `.`
- `__str__()`: `@<nombre_usuario>`

**Cliente (hereda de Usuario)**
- Atributos: `socio`, `carrito` (lista de Producto), `valoraciones` (diccionario Producto → nota)
- `anyadir_al_carrito(producto)`: Exception si no hay stock o si es un Videojuego y el cliente no tiene edad; si no, lo añade y resta 1 al stock
- `total_carrito()`: suma de precios; 10 % de descuento si es socio
- `valorar(producto, puntuacion)`: Exception si no está en el carrito o la nota no está entre 1 y 5; guarda la nota en el diccionario del cliente y en la lista del producto
- `__str__()`: `Cliente @<nombre_usuario>` y ` [socio]` si lo es

**Empleado (hereda de Usuario)**
- Atributos: `puesto`, `incidencias_resueltas`
- `reponer_stock(producto, cantidad)`: Exception si la cantidad es ≤ 0; si no, la suma al stock
- `retirar_juego(videojuego)`: Exception si no es un Videojuego; si lo es, pone su stock a 0 y suma 1 a las incidencias resueltas
- `__str__()`: `Empleado @<nombre_usuario> (<puesto>)`

### 3. Módulo main

1. Crear 1 producto de cada tipo.
2. Crear 2 clientes (uno socio y otro no) y 1 empleado.
3. Añadir productos al carrito con `try/except`, con al menos un intento que falle.
4. Un cliente valora un producto y el empleado retira el videojuego.
5. Con bucles: stock total, producto mejor valorado y producto peor valorado.

## Salida

```
Cliente @Capi añade [Videojuego] Valorant para pc (PEGI 18)
error: No apto para jugar este juego
Empleado @empleado1 (jefe) lleva 534 incidencias resueltas
stock total: 44
mejor valorado: [Videojuego] Valorant para pc (PEGI 18)
peor valorado: [Consola] Xbox Xbox one - 500 GB
```
