'''
    1. Um professor de matemática decide implementar um programa que ajuda no estudo de funções de 
    primeiro e segundo graus. Faça o que se pede:
'''

'''
    a) Implemente uma função nomeada calcularZeroFuncaoPrimeiroGrau para 
    calcular o zero de uma função de primeiro grau.
    
    explicação da função: A função de primeiro grau é representada pela equação f(x) = ax + b, onde a e b são coeficientes. 
    O zero da função ocorre quando f(x) = 0, ou seja, quando a*x + b = 0. 
    Para encontrar o valor de x que satisfaz essa equação, 
    podemos rearranjar a equação para obter x = -b / a. 
    A função calcularZeroFuncaoPrimeiroGrau recebe os coeficientes a e b como parâmetros e retorna o valor de x que representa o zero da função.
    
    importante é a função checar se o coeficiente "a" é diferente de zero, pois se "a" for igual a zero, 
    a função não será de primeiro grau e não terá um zero definido.
'''

def calcular_zero_funcao_primeiro_grau(a,b):
    if(a == 0):
        raise ValueError("O coeficiente 'a' não pode ser zero em uma função de primeiro grau.")
    return -b / a;

'''
    b) Implemente uma função nomeada calcularDelta para calcular o Delta da Fórmula de Bhaskara.
        Dica: funções de segundo grau têm o formato $f(x)=y=a * x^2 + b * x + c, onde a, b e c são coeficientes.
        Dica: o Delta da Fórmula de Bhaskara é dado por Delta = b^2 - 4 * a * c.
'''
def calcular_delta(a, b, c):
    if(a == 0):
        raise ValueError("O coeficiente 'a' não pode ser zero em uma função de segundo grau.")
    return (b*b) - (4 * a * c);

'''
    c) Implemente uma função nomeada calcularRaizesFuncaoSegundoGrau para calcular as raízes de uma função de segundo grau.
        Dica: a função deve receber os coeficientes a, b e c como parâmetros e utilizar a função calcularDelta para obter o valor de Delta.
        Dica: com o valor de Delta, você pode determinar o número de raízes da função:
            - Se Delta > 0, a função possui duas raízes reais e distintas.
            - Se Delta = 0, a função possui uma raiz real dupla.
            - Se Delta < 0, a função não possui raízes reais.
        Dica: utilize a Fórmula de Bhaskara para calcular as raízes quando Delta >= 0:
            - x1 = (-b + sqrt(Delta)) / (2 * a)
            - x2 = (-b - sqrt(Delta)) / (2 * a)
'''
def calcular_raizes_funcao_segundo_grau(a, b, c):
    delta = calcular_delta(a, b, c);
    
    if delta < 0:
        return None; # possui raiz real não pae
    elif delta == 0:
        x = -b / (2 * a);
        return (x,); # retorna uma tupla com uma raiz real dupla
    else:
        x1 = (-b + delta**0.5) / (2 * a);
        x2 = (-b - delta**0.5) / (2 * a);
        return (x1, x2); 
    

print(calcular_raizes_funcao_segundo_grau(1, -3, 2));
print(calcular_raizes_funcao_segundo_grau(1, -3, 2));
print(calcular_raizes_funcao_segundo_grau(1, 2, 1));


'''
    4. O que define fundamentalmente um procedimento ou função recursiva no VisuAlg?

    a) É uma estrutura que utiliza obrigatoriamente os comandos 'para' ou 'enquanto' para repetir um bloco de código.
    b) É um subprograma que faz uma chamada a si mesmo, de forma direta ou indireta, durante sua execução.
    c) É um algoritmo que executa apenas uma vez e encerra o programa principal sem retornar valores.
    d) É uma função que só pode ser invocada por outras funções nativas do sistema, nunca pelo usuário.
    
    gabarito: B
    
    Explicação: Uma função recursiva é aquela que se chama a si mesma, 
    seja de forma direta (chamando a própria função) ou indireta (chamando outra função que eventualmente chama a primeira). 
    Isso permite que problemas complexos sejam resolvidos de maneira mais simples, dividindo-os em subproblemas menores.
'''
#exemplo de função recursiva em Python
def fatorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fatorial(n - 1)
    
# com fibonacci:

'''
    explicação de fibonacci: 
    A sequência de Fibonacci é uma série de números em que cada número é a soma dos dois anteriores.
    A sequência começa com 0 e 1, e os próximos números são gerados somando os dois números anteriores. 
    A função calcula_fibonacci(n) recebe um número inteiro n e retorna o n-ésimo número da sequência de Fibonacci. 
'''
def calcula_fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return calcula_fibonacci(n - 1) + calcula_fibonacci(n - 2);

print(calcula_fibonacci(10));  # Saída: 55
print(calcula_fibonacci(5));   # Saída: 5 porque a sequência é: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55 

