# Simulacro DWES T1 — Plataforma de entretenimiento

Simulacro original del profesor, corregido y comentado. El enunciado original está en [`enunciado.txt`](enunciado.txt).

## Cómo ejecutarlo

```bash
python main.py
```

Ejecútalo desde esta carpeta para que funcionen los imports.

## Estructura

| Archivo | Contenido |
| --- | --- |
| `contenidos.py` | `Contenido` y sus hijas `Pelicula`, `Serie`, `Podcast` y `Directo` |
| `usuarios.py` | `Cuenta` y sus hijas `Suscriptor` y `Moderador` |
| `main.py` | Creación de objetos y estadísticas con bucles |

## Correcciones respecto a la solución original

- `valorar(contenido, puntuacion)` recibe ahora el contenido como parámetro, tal como pide el enunciado.
- `Pelicula.__str__` usa `[Pelicula]`, igual que el enunciado.
- Comentarios en todas las clases y métodos.

## Enunciado

### Módulo contenidos

**Contenido**
- Atributos: `titulo`, `anyo_lanzamiento`, `duracion_minutos`, `premium`, `valoraciones` (lista de enteros)
- `es_novedad()`: True si se lanzó en 2025 o 2026
- `calcular_puntuacion_media()`: media de las valoraciones con decimales; 0.0 si la lista está vacía
- `__str__()`: `[Contenido] <titulo> (<anyo_lanzamiento>)`

**Pelicula (hereda de Contenido)**
- Atributos: `director`, `genero`, `reparto` (lista de textos)
- `participa_actor(nombre_actor)`: True si el actor está en el reparto
- `__str__()`: `[Pelicula] <titulo>, dirigida por <director> (<puntuación media>/10)`

**Serie (hereda de Contenido)**
- Atributos: `num_temporadas`, `episodios_por_temporada`, `en_emision`
- `get_total_episodios()`: temporadas × episodios por temporada
- `__str__()`: `[Serie] <titulo> - <num_temporadas> temporadas`

**Podcast (hereda de Contenido)**
- Atributos: `presentador`, `tematica`, `num_invitados`
- `tiene_tertulia()`: True si hay más de 2 invitados
- `__str__()`: `[Podcast] <titulo>, con <presentador>`

**Directo (hereda de Contenido)**
- Atributos: `streamer`, `espectadores_actuales`, `categoria`
- `es_viral()`: True si hay más de 10000 espectadores
- `__str__()`: `[Directo] <titulo>, por <streamer> (<espectadores_actuales> espectadores)`

### Módulo usuarios

**Cuenta**
- Atributos: `nombre_usuario`, `contrasenya`, `anyo_nacimiento`
- `contrasenya_segura()`: True si la contraseña tiene más de 10 caracteres
- `__str__()`: `@<nombre_usuario>`

**Suscriptor (hereda de Cuenta)**
- Atributos: `contenido_actual` (Contenido), `premium`, `valoraciones` (diccionario Contenido → entero)
- `puede_ver_contenido()`: cualquiera ve lo no premium; lo premium solo si el suscriptor es premium
- `valorar(contenido, puntuacion)`: Exception si no puede verlo o si la nota no está entre 0 y 10; guarda la nota en su diccionario y en la lista del contenido
- `__str__()`: `Suscriptor @<nombre_usuario>`

**Moderador (hereda de Cuenta)**
- Atributos: `nivel_acceso`, `reportes_resueltos`
- `cerrar_directo(directo)`: Exception si no es un Directo; si lo es, pone los espectadores a 0 y suma 1 a los reportes resueltos
- `__str__()`: `Moderador @<nombre_usuario> (Nivel <nivel_acceso>)`

### Módulo main

1. Crear 1 contenido de cada tipo (sin el tipo Contenido).
2. Crear 3 suscriptores.
3. Crear 1 moderador y cerrar el directo.
4. Con bucles: duración total, contenido con mejor puntuación media y contenido con menor puntuación media.

## Salida

```
Duración total: 380203
Mejor puntuado: [Serie] Juego der Gorfo - 7 temporadas
Peor puntuado: [Pelicula] Bransonverse, dirigida por Daniel Pavón (1.0/10)
```

La Serie y el Directo empatan con media 9. Gana la Serie porque aparece antes en la lista y la comparación usa `>`, que no sustituye en caso de empate.
