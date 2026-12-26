def concatenar_dados(info1: str, info2: str) -> str:
    """Concatena duas strings separadas por um espaço."""
    return f"{info1} {info2}"


def main() -> None:
    info1 = input("Digite a primeira informação: ")
    info2 = input("Digite a segunda informação: ")
    print("As informações concatenadas são:", concatenar_dados(info1, info2))


if __name__ == "__main__":
    main()
