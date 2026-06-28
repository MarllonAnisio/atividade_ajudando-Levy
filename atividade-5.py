'''
Uma estudante de programação pretende se aperfeiçoar sobre recursão. 
Para tal, ela teve algumas ideias: implementar problemas matemáticos possíveis com recursão. 
Faça o que se pede.
'''

# a) Implemente uma procedimento que faz uma contagem regressiva, de N a 0 utilizando somente recursão.
def contagem_regressiva(n):
    if n < 0:
        print("Contagem regressiva concluída!")
        return
    print(n)
    contagem_regressiva(n - 1)

contagem_regressiva(10)

# b) Implemente uma função que calcula a multiplicação de dois números inteiros. 
# Contudo, não utilize o operador de multiplicação, utilize somente o operador de soma e recursão.
def multiplicacao_por_soma_com_recursao(a, b):
    if b == 0:
        return 0
    elif b < 0:
        return -multiplicacao_por_soma_com_recursao(a, -b)
    else:
        return a + multiplicacao_por_soma_com_recursao(a, b - 1)

print(f"5 * 3 = {multiplicacao_por_soma_com_recursao(5, 3)}")  # Saída: 15
print(f"4 * 2 = {multiplicacao_por_soma_com_recursao(4, 2)}")  # Saída: 8


# c) Implemente uma função que calcula a potenciação de dois números inteiros. 
# Contudo, não utilize o operador de potenciação, utilize somente o operador de multiplicação e recursão.
def calculando_potencia_com_recursao(base, expoente):
    if expoente == 0:
        return 1
    elif expoente < 0:
        raise ValueError("O expoente deve ser um número inteiro não negativo.")
    else:
        return base * calculando_potencia_com_recursao(base, expoente - 1)

print(f"2 elevado a 3 = {calculando_potencia_com_recursao(2, 3)}") # Saída: 8