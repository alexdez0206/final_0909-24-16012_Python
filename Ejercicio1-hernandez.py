#Escribe un programa que muestre la tabla de multiplicar del 5, pero debera mostrar unicamente los numeros pares multiplicados por 5, utilizando el ciclo while
numero = 5
contador = 1            
while contador <= 10:
    resultado = numero * contador
    if resultado % 2 == 0:
        print(f"{numero} x {contador} = {resultado}")
    contador += 1       

        