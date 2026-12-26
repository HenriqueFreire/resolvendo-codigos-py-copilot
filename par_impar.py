def verificar_par_ou_impar(numero: int) -> str:
    """Retorna 'par' se o número inteiro for divisível por 2, caso contrário 'ímpar'."""
    return "par" if numero % 2 == 0 else "ímpar"


def main() -> None:
    numero = int(input("Digite um número inteiro: "))
    print(f"O número {numero} é {verificar_par_ou_impar(numero)}.")


if __name__ == "__main__":
    main()
