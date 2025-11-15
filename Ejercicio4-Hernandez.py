numero = 1
suma = 0        
for numero in range(1, 31):
    if numero % 2 != 0:
        suma = suma + numero    
print(f"La suma de los numeros impares desde el 1 hasta el 30 es: {suma}")
