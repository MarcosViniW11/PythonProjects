print("Calculadora interpretada (digite 'sair' para encerrar o programa)")

while True:

    try:
        entrada = input("> ")

        if entrada.lower() in ['sair','exit','quit']:
            break

        resultado = eval(entrada)
        print(resultado)

    except ZeroDivisionError:
        print("ERROR divisão por 0")

    except Exception:
        print("ERROR Expressão invalida!")

