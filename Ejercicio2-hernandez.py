
numero = 5
for contador in range(1, 11):
    resultado = numero * contador
    if resultado % 2 != 0:
        print(f"{numero} x {contador} = {resultado}")