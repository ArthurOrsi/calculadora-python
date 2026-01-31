while True:
    per = input("Você quer ter acesso à calculadora? ").strip().lower()
    if per != "sim":
        print("Sem problemas!")
        break

    name = input("Qual o seu nome? ")
    idade = int(input("Qual a sua idade? "))

    if idade < 18:
        print(f"{name}, você é menor de idade, não podemos liberar a calculadora!")
    else:
        print(f"{name}, a calculadora foi liberada!!")

        conta = input(
            "Qual conta você quer fazer?\n"
            "A = Adição\n"
            "B = Subtração\n"
            "C = Multiplicação\n"
            "D = Divisão\n"
        ).upper()

        numeros = []
        print("Digite os números (digite 'fim' para finalizar):")

        while True:
            entrada = input("> ")
            if entrada.lower() == "fim":
                break
            numeros.append(float(entrada))

        if len(numeros) < 2:
            print("Digite pelo menos dois números!")
            continue

        if conta == "A":
            resultado = sum(numeros)

        elif conta == "B":
            resultado = numeros[0]
            for n in numeros[1:]:
                resultado -= n

        elif conta == "C":
            resultado = 1
            for n in numeros:
                resultado *= n

        elif conta == "D":
            resultado = numeros[0]
            for n in numeros[1:]:
                if n == 0:
                    print("Erro: divisão por zero!")
                    break
                resultado /= n
            else:
                print(f"{name}, o resultado é: {resultado}")
                continue

        else:
            print("Opção inválida!")
            continue

        print(f"{name}, o resultado é: {resultado}")

    voltar = input("Deseja voltar para a calculadora? (sim/não) ").strip().lower()
    if voltar != "sim":
        print("Programa encerrado 👋")
        break
