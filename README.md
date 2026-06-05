# Conversor de Unidades

Aplicacion de consola para convertir entre unidades de longitud, peso y temperatura.

## Como ejecutar

```bash
python conversor.py
```

## Funciones

| Funcion                                         | Que hace                                                 |
| ----------------------------------------------- | -------------------------------------------------------- |
| `convertir_longitud(valor, origen, destino)`    | Convierte entre km, m, cm, mm, mi, ft, in                |
| `convertir_peso(valor, origen, destino)`        | Convierte entre kg, g, mg, lb, oz                        |
| `convertir_temperatura(valor, origen, destino)` | Convierte entre Celsius, Fahrenheit y Kelvin             |
| `menu_longitud()`                               | Pide datos al usuario y muestra resultado de longitud    |
| `menu_peso()`                                   | Pide datos al usuario y muestra resultado de peso        |
| `menu_temperatura()`                            | Pide datos al usuario y muestra resultado de temperatura |
| `mostrar_menu()`                                | Imprime el menu principal                                |
| `main()`                                        | Controla el flujo principal en un bucle                  |

## Unidades disponibles

| Categoria   | Unidades                                      |
| ----------- | --------------------------------------------- |
| Longitud    | `km`, `m`, `cm`, `mm`, `mi`, `ft`, `in`       |
| Peso        | `kg`, `g`, `mg`, `lb`, `oz`                   |
| Temperatura | `c` (Celsius), `f` (Fahrenheit), `k` (Kelvin) |

## Diagrama de flujo

```
Inicio
  |
  V
mostrar_menu()
  |
  V
Opcion?
  |- "1" -> menu_longitud()
  |              |
  |              V
  |         input valor, origen, destino
  |              |
  |              V
  |         convertir_longitud() -> mostrar resultado -> menu
  |
  |- "2" -> menu_peso()
  |              |
  |              V
  |         input valor, origen, destino
  |              |
  |              V
  |         convertir_peso() -> mostrar resultado -> menu
  |
  |- "3" -> menu_temperatura()
  |              |
  |              V
  |         input valor, origen, destino
  |              |
  |              V
  |         convertir_temperatura() -> mostrar resultado -> menu
  |
  |- "4" -> Salir
  |
  `- otra -> "Opcion no valida" -> menu
```

## Logica de conversion

- **Longitud y peso**: se convierte el valor a la unidad base (metros / kg) y luego a la unidad destino.
- **Temperatura**: conversion directa entre Celsius, Fahrenheit y Kelvin con formulas especificas.

## Tecnologias

- Python 3
