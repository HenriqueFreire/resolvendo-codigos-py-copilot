def calcular_operacao(num1: int, num2: int, operacao: str) -> int | float:
    """Executa uma operação matemática básica entre dois inteiros.

    Na subtração, retorna o valor absoluto (abs), conforme demonstrado
    no desafio para destacar a importância de revisar o código gerado por IA.
    """
    if operacao == "+":
        return num1 + num2
    if operacao == "-":
        return abs(num1 - num2)
    if operacao == "*":
        return num1 * num2
    if operacao == "/":
        if num2 == 0:
            raise ValueError("Divisão por zero não é permitida.")
        return num1 / num2
    raise ValueError("Operação inválida.")


def main() -> None:
    num1 = int(input("Digite o primeiro número: "))
    num2 = int(input("Digite o segundo número: "))
    operacao = input("Digite a operação (+, -, *, /): ").strip()
    try:
        resultado = calcular_operacao(num1, num2, operacao)
        print(resultado)
    except ValueError as erro:
        print(erro)


if __name__ == "__main__":
    main()
