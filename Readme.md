# Atividade Prática — Algoritmos Matemáticos, Modularização e Recursividade

> **Contexto:** Tradução de pseudocódigo VisuAlg para Python, abordando funções matemáticas, modularização e o paradigma de recursividade.

---

## Questão 3 — Funções de Primeiro e Segundo Graus

> Um professor de matemática decide implementar um programa que ajuda no estudo de funções de primeiro e segundo graus. Faça o que se pede.

### a) `calcularZeroFuncaoPrimeiroGrau`

Implemente uma função para calcular o zero de uma função de primeiro grau.

**Dica:** Funções de primeiro grau têm o formato $f(x) = y = a \cdot x + b$.  
Para achar o zero, faça $y = 0$:

$$
0 = a \cdot x + b \implies -b = a \cdot x \implies x = \frac{-b}{a}
$$

```python
def calcular_zero_funcao_primeiro_grau(a, b):
    if a == 0:
        raise ValueError("O coeficiente 'a' não pode ser zero em uma função de primeiro grau.")
    return -b / a
```

---

### b) `calcularDelta`

Implemente uma função para calcular o Delta da Fórmula de Bhaskara.

**Dica:** Funções de segundo grau têm o formato $f(x) = y = a \cdot x^2 + b \cdot x + c$.  
O Delta é dado por:

$$\Delta = b^2 - 4 \cdot a \cdot c$$

```python
def calcular_delta(a, b, c):
    if a == 0:
        raise ValueError("O coeficiente 'a' não pode ser zero em uma função de segundo grau.")
    return (b * b) - (4 * a * c)
```

---

### c) `possuiZeroReal`

Implemente uma função que indica se uma função de segundo grau possui zeros reais.  
O retorno deve ser lógico: `verdadeiro` para zeros reais, `falso` caso contrário.

**Dica:** Use `calcularDelta`. Funções com $\Delta < 0$ não possuem zeros reais.

```python
# Representado na implementação Python pelo retorno da própria função de raízes:
# - Delta < 0  → retorna None   (sem raízes reais)
# - Delta = 0  → retorna (x,)   (uma raiz real dupla)
# - Delta > 0  → retorna (x1, x2) (duas raízes reais)
```

---

### d) `calcularZerosFuncaoSegundoGrau` (Fórmula de Bhaskara)

Implemente um procedimento para calcular os zeros de uma função de segundo grau com a Fórmula de Bhaskara.  
Use variáveis locais `primeiroZero` e `segundoZero`.

**Dica:** A Fórmula de Bhaskara é dada por:

$$x = \frac{-b \pm \sqrt{\Delta}}{2 \cdot a}$$

Ou seja:

$$x_1 = \frac{-b + \sqrt{\Delta}}{2 \cdot a} \qquad x_2 = \frac{-b - \sqrt{\Delta}}{2 \cdot a}$$

- $\Delta < 0$ → nenhum zero real
- $\Delta = 0$ → um zero real: $x_1 = x_2 = \frac{-b}{2 \cdot a}$
- $\Delta > 0$ → dois zeros reais

> **Dica:** Para calcular a raiz quadrada no VisuAlg, utilize a função `RAIZQ()`.

```python
def calcular_raizes_funcao_segundo_grau(a, b, c):
    delta = calcular_delta(a, b, c)

    if delta < 0:
        return None                          # sem raízes reais
    elif delta == 0:
        x = -b / (2 * a)
        return (x,)                          # raiz real dupla
    else:
        x1 = (-b + delta ** 0.5) / (2 * a)
        x2 = (-b - delta ** 0.5) / (2 * a)
        return (x1, x2)                      # duas raízes reais

# Testes:
print(calcular_raizes_funcao_segundo_grau(1, -3, 2))  # (2.0, 1.0)
print(calcular_raizes_funcao_segundo_grau(1,  2, 1))  # (-1.0,)
```

> 📄 Arquivo fonte: [`atividade-3e4.py`](./atividade-3e4.py)

---

## Questão 4 — Conceito de Recursividade no VisuAlg

> O que define fundamentalmente um procedimento ou função recursiva no VisuAlg?

| Opção | Descrição |
|-------|-----------|
| a) | É uma estrutura que utiliza obrigatoriamente os comandos `para` ou `enquanto` para repetir um bloco de código. |
| **b)** | **É um subprograma que faz uma chamada a si mesmo, de forma direta ou indireta, durante sua execução.** ✅ |
| c) | É um algoritmo que executa apenas uma vez e encerra o programa principal sem retornar valores. |
| d) | É uma função que só pode ser invocada por outras funções nativas do sistema, nunca pelo usuário. |

**Gabarito: B**

> **Explicação:** Uma função recursiva é aquela que se chama a si mesma — de forma direta (chamando a própria função) ou indireta (chamando outra função que eventualmente chama a primeira). Isso permite resolver problemas complexos dividindo-os em subproblemas menores, com um **caso base** que encerra as chamadas.

```python
# Exemplo clássico: Fatorial
def fatorial(n):
    if n == 0 or n == 1:
        return 1
    return n * fatorial(n - 1)

# Exemplo com Fibonacci
def calcula_fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    return calcula_fibonacci(n - 1) + calcula_fibonacci(n - 2)

print(calcula_fibonacci(10))  # 55
print(calcula_fibonacci(5))   # 5
```

> 📄 Arquivo fonte: [`atividade-3e4.py`](./atividade-3e4.py)

---

## Questão 5 — Recursividade Aplicada

> Uma estudante de programação pretende se aperfeiçoar sobre recursão. Para tal, ela teve algumas ideias: implementar problemas matemáticos possíveis com recursão. Faça o que se pede.

### a) Contagem Regressiva (de N até 0)

Implemente um **procedimento** que faz uma contagem regressiva de N a 0, utilizando **somente recursão**.

**Dica:** A decomposição é a chamada interna do procedimento com o número subtraído em 1.  
O **caso base** é quando o número for igual a 0 — deve-se somente imprimi-lo.

```python
def contagem_regressiva(n):
    if n < 0:
        print("Contagem regressiva concluída!")
        return
    print(n)
    contagem_regressiva(n - 1)

contagem_regressiva(10)
# Saída: 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0, Contagem regressiva concluída!
```

---

### b) Multiplicação via Adição (sem o operador `*`)

Implemente uma **função** que calcula a multiplicação de dois números inteiros **sem usar o operador de multiplicação** — utilize apenas soma e recursão.

**Dica:** A multiplicação pode ser decomposta em somas sucessivas. O segundo operando serve como contador regressivo.  
O **caso base** é quando o contador for igual a 0, retornando 0.

$$\text{multRec}(5,3) = 5 + \text{multRec}(5,2)$$
$$\text{multRec}(5,3) = 5 + (5 + \text{multRec}(5,1))$$
$$\text{multRec}(5,3) = 5 + (5 + (5 + \text{multRec}(5,0)))$$
$$\text{multRec}(5,3) = 5 + (5 + (5 + 0)) = 15$$

```python
def multiplicacao_por_soma_com_recursao(a, b):
    if b == 0:
        return 0
    elif b < 0:
        return -multiplicacao_por_soma_com_recursao(a, -b)
    return a + multiplicacao_por_soma_com_recursao(a, b - 1)

print(f"5 * 3 = {multiplicacao_por_soma_com_recursao(5, 3)}")  # 15
print(f"4 * 2 = {multiplicacao_por_soma_com_recursao(4, 2)}")  # 8
```

---

### c) Potenciação via Multiplicação (sem o operador `**`)

Implemente uma **função** que calcula a potenciação de dois números inteiros **sem usar o operador de potenciação** — utilize apenas multiplicação e recursão.

**Dica:** A potenciação pode ser decomposta em multiplicações sucessivas da mesma base, subtraindo o expoente em 1 a cada chamada.  
A regra é: $a^{n+1} = a^n \times a$  
O **caso base** é $a^0 = 1$ (contudo, lembre-se que $a^1 = a$).

$$2^3 = 2^1 \times 2^2$$
$$2^3 = 2^1 \times (2^1 \times 2^1)$$
$$2^3 = 2^1 \times (2^1 \times (2^1 \times 1))$$
$$2^3 = 2 \times 2 \times 2 = 8$$

$$2^4 = 2 \times 2 \times 2 \times 2 = 16$$

```python
def calculando_potencia_com_recursao(base, expoente):
    if expoente == 0:
        return 1
    elif expoente < 0:
        raise ValueError("O expoente deve ser um número inteiro não negativo.")
    return base * calculando_potencia_com_recursao(base, expoente - 1)

print(f"2 elevado a 3 = {calculando_potencia_com_recursao(2, 3)}")  # 8
print(f"2 elevado a 4 = {calculando_potencia_com_recursao(2, 4)}")  # 16
```

> 📄 Arquivo fonte: [`atividade-5.py`](./atividade-5.py)

---

## Resumo dos Conceitos Aplicados

| Conceito | Descrição |
|----------|-----------|
| **Modularização** | Quebra da lógica em funções menores e independentes (SRP — Princípio da Responsabilidade Única) |
| **Função de 1º grau** | $f(x) = ax + b$ → zero: $x = \frac{-b}{a}$ |
| **Função de 2º grau** | $f(x) = ax^2 + bx + c$ → Bhaskara: $x = \frac{-b \pm \sqrt{\Delta}}{2a}$ |
| **Delta (Discriminante)** | $\Delta = b^2 - 4ac$ determina a quantidade de raízes reais |
| **Recursividade** | Subprograma que chama a si mesmo; exige um **caso base** para evitar loop infinito |
| **Caso Base** | Condição de parada da recursão (ex: `b == 0`, `n < 0`, `expoente == 0`) |
| **Decomposição** | Simplificação do problema em chamadas menores na pilha de execução |

---

> **Conclusão:** A atividade demonstrou com sucesso a transição do pseudocódigo VisuAlg para Python, aplicando tratamentos de erro (`raise ValueError`), tuplas para múltiplos retornos e isolamento de escopo computacional, reforçando boas práticas de **Clean Code** no desenvolvimento de software.