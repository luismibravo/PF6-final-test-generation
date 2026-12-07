import json
import requests


def dish_fetch(num):
    response = requests.get("https://api-colombia.com/api/v1/TypicalDish")
    dishes = json.loads(response.content)

    for dish in dishes:
        if dish["id"] == num:
            return dish

    return {}


def main():
    print("¡Bienvenido al menú de platos típicos de Colombia!")
    response = requests.get("https://api-colombia.com/api/v1/TypicalDish")
    dishes = json.loads(response.content)

    for dish in dishes:
        print(f"{dish['id']}. {dish['name']}")

    try:
        num = int(input("\nIngresa el número del plato que deseas consultar: "))
        plato = dish_fetch(num)

        if plato:
            print(f"\nPlato: {plato['name']}")
            print(f"Departamento: {plato['department']['name']}")
            print(f"Ingredientes: {plato['ingredients']}")
            print(f"Descripción: {plato['description']}")
        else:
            print("No se encontró un plato con ese número.")
    except ValueError:
        print("Por favor, ingresa un número válido.")


if __name__ == "__main__":
    main()


