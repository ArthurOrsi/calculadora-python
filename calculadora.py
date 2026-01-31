def painel():
    print("=" * 30)
    print("   PAINEL DA CALCULADORA")
    print("=" * 30)
    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("0 - Sair")
    print("=" * 30)


def pegar_numeros():
    numeros = []
    print("Digite os números (digite 'fim' para finalizar):")
    while True:
        entrada = input("> ")
        if entrada.lower() == "fim":
            break
        numeros.append(float(entrada))
    return numeros


while True:
    acesso = input("Você quer ter acesso à calculadora? ").strip().lower()
    if acesso != "sim":
        print("Sem problemas!")
        break

    nome = input("Qual o seu nome? ")
    idade = int(input("Qual a sua idade? "))

    if idade < 18:
        print(f"{nome}, acesso negado (menor de idade).")
        continue

    while True:
        painel()
        escolha = input("Escolha uma opção: ")

        if escolha == "0":
            print("Saindo do painel...")
            break

        numeros = pegar_numeros()

        if len(numeros) < 2:
            print("Digite pelo menos dois números!")
            continue

        if escolha == "1":
            resultado = sum(numeros)

        elif escolha == "2":
            resultado = numeros[0]
            for n in numeros[1:]:
                resultado -= n

        elif escolha == "3":
            resultado = 1
            for n in numeros:
                resultado *= n

        elif escolha == "4":
            resultado = numeros[0]
            for n in numeros[1:]:
                if n == 0:
                    print("Erro: divisão por zero!")
                    break
                resultado /= n
            else:
                print(f"Resultado: {resultado}")
                continue

        else:
            print("Opção inválida!")
            continue

        print(f"Resultado: {resultado}")

    voltar = input("Deseja voltar ao início? (sim/não) ").strip().lower()
    if voltar != "sim":
        print("Programa encerrado 👋")
        break
