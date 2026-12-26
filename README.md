# Resolvendo Códigos em Python com o GitHub Copilot

Soluções em Python para o Lab Project **Utilizando as Ferramentas do GitHub para Solucionar Algoritmos em Python**, da **Formação GitHub Certification** (DIO), baseado no repositório de referência [`alinealien/resolvendo-codigos-py-copilot`](https://github.com/alinealien/resolvendo-codigos-py-copilot).

O projeto inclui os **3 algoritmos desenvolvidos nas aulas** e os **3 desafios extras** propostos no repositório de referência, acompanhados de testes unitários com `unittest` e `Dockerfile`.

## Desafios implementados

### 1. Concatenando Dados ([`concat_dados.py`](./concat_dados.py))
Recebe duas strings do usuário e retorna ambas concatenadas com um espaço entre elas.
- **Conceitos:** manipulação de strings, concatenação, entrada de dados (`input()`).

### 2. Repetindo Textos ([`repet_txt.py`](./repet_txt.py))
Recebe uma string e um número inteiro, retornando o texto repetido `n` vezes com espaço entre as repetições (ou string vazia se `n <= 0`).
- **Conceitos:** strings, inteiros (`int`), repetição e formatação de saída.

### 3. Operações Matemáticas Simples ([`ope_mat.py`](./ope_mat.py))
Recebe dois números inteiros e a operação desejada (`+`, `-`, `*`, `/`).
- **Detalhe importante:** na subtração (`-`), retorna o **valor absoluto** (`abs(num1 - num2)`), conforme destacado na aula para reforçar a revisão crítica do código gerado por IA (por exemplo, `2 - 5` retorna `3`). Também trata divisão por zero e operação inválida com `ValueError`.
- **Conceitos:** operadores aritméticos, condicionais (`if/elif/else`), validação de entrada e revisão de código.

### 4. Verificando Números Pares e Ímpares ([`par_impar.py`](./par_impar.py)) *(extra)*
Recebe um número inteiro e verifica se ele é par ou ímpar usando o operador de módulo (`%`).
- **Conceitos:** condicionais, operador `%`.

### 5. Calculando Média de Notas ([`media_notas.py`](./media_notas.py)) *(extra)*
Recebe três notas numéricas (`float`) e calcula a média aritmética.
- **Conceitos:** variáveis, operadores aritméticos (`+`, `/`), formatação numérica (`:.2f`).

### 6. Verificando Palíndromos ([`palindromo.py`](./palindromo.py)) *(extra)*
Recebe uma palavra ou frase e verifica se ela é um palíndromo, ignorando maiúsculas, espaços e pontuação.
- **Conceitos:** manipulação de strings, normalização e fatiamento reverso (`[::-1]`).

## Como executar

### Com Python local
```bash
python3 concat_dados.py
python3 repet_txt.py
python3 ope_mat.py
python3 par_impar.py
python3 media_notas.py
python3 palindromo.py
```

Para rodar os testes unitários:
```bash
python3 -m unittest discover -s tests -v
```

### Com Docker
Construa a imagem e execute a suíte de testes:
```bash
docker build -t resolvendo-codigos-py-copilot .
docker run --rm resolvendo-codigos-py-copilot
```

Para executar um script específico de forma interativa:
```bash
docker run --rm -it resolvendo-codigos-py-copilot python ope_mat.py
```

## Referências
- Repositório de referência: <https://github.com/alinealien/resolvendo-codigos-py-copilot>
- Documentação oficial do Python: <https://docs.python.org/3/>
- Documentação do GitHub: <https://docs.github.com/>
