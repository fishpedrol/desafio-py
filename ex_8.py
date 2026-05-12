def menu():
    while True:
        print("Calculadora:")
        print("1 - Adição")
        print("2 - Subtração")
        print("3 - Multiplicação")
        print("4 - Divisão")
        print("5 - Sair do programa")
        opcao = input("Selecione sua opção: ")

        if opcao == '5':
            print("Saindo do programa.")
            break
        elif opcao in ['1', '2', '3', '4']:
            try:
                num1 = float(input("Digite o primeiro número: "))
                num2 = float(input("Digite o segundo número: "))
            except ValueError:
                print("Entrada inválida. Por favor, digite números válidos.")
                continue

            if opcao == '1':
                print("Resultado:", adicao(num1, num2))
            elif opcao == '2':
                print("Resultado:", subtracao(num1, num2))
            elif opcao == '3':
                print("Resultado:", multiplicacao(num1, num2))
            elif opcao == '4':
                resultado = divisao(num1, num2)
                print("Resultado:", resultado)
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()