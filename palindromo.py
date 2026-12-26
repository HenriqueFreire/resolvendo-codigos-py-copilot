def eh_palindromo(texto: str) -> bool:
    """Verifica se uma palavra ou frase é um palíndromo (ignorando espaços e maiúsculas)."""
    normalizado = "".join(char.lower() for char in texto if char.isalnum())
    return bool(normalizado) and normalizado == normalizado[::-1]


def main() -> None:
    palavra = input("Digite uma palavra ou frase: ")
    if eh_palindromo(palavra):
        print(f"'{palavra}' é um palíndromo.")
    else:
        print(f"'{palavra}' não é um palíndromo.")


if __name__ == "__main__":
    main()
