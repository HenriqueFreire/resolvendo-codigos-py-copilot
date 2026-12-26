def repetir_texto(texto: str, numero: int) -> str:
    """Repete uma string `numero` vezes, separando as ocorrências por espaço."""
    if numero <= 0:
        return ""
    return " ".join([texto] * numero)


def main() -> None:
    texto = input("Digite uma string: ")
    numero = int(input("Digite um número inteiro: "))
    print(repetir_texto(texto, numero))


if __name__ == "__main__":
    main()
