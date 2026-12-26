def calcular_media(nota1: float, nota2: float, nota3: float) -> float:
    """Calcula a média aritmética de três notas."""
    return (nota1 + nota2 + nota3) / 3


def main() -> None:
    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))
    nota3 = float(input("Digite a terceira nota: "))
    media = calcular_media(nota1, nota2, nota3)
    print(f"A média das notas é: {media:.2f}")


if __name__ == "__main__":
    main()
