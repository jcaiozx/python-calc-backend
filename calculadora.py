def soma(a, b): return a + b
def subtracao(a, b): return a - b
def multiplicacao(a, b): return a * b
def divisao(a, b): 
    if b == 0:
        return "Erro: Divisão por zero!"
    return a / b

print("Seja bem-vindo(a) a minha calculadora!")

while True: # Loop para a calculadora continuar rodando
    print("\n1-Somar | 2-Subtrair | 3-Multiplicação | 4-Divisão | 0-Sair")
    
    try:
        opcao = int(input("Escolha a operação: "))
        
        if opcao == 0:
            print("Encerrando... Até logo!")
            break
            
        if opcao in [1, 2, 3, 4]:
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))

            if opcao == 1:
                print("Resultado:", soma(num1, num2))
            elif opcao == 2:
                print("Resultado:", subtracao(num1, num2))
            elif opcao == 3:
                print("Resultado:", multiplicacao(num1, num2))
            elif opcao == 4:
                print("Resultado:", divisao(num1, num2))
        else:
            print("Opção inválida! Escolha entre 0 e 4.")

    except ValueError: # Aqui tratamos o erro que você recebeu!
        print("Erro: Por favor, digite apenas números válidos.")
