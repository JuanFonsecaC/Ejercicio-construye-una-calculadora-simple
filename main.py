# Operacion de suma
num1 = int(input("Escribe el primer numero: "))
num2 = int(input("Escribe el segundo numero: "))

resultado = num1 + num2
print(f"La suma es: {resultado}")

# Menu de opciones
print("Bienvenido al menu principal: ")
print("1. Restar")
print("2. Multiplicar")
print("3. Dividir")
print("4. Modulo")
print("5. Suma de 3 numeros")
print("6. Operacion libre")

opcion = input("Elige una opcion del 1 al 6: ")

#Operacion de resta
if opcion == "1":
    print(f"El resultado de la resta es: {num1 - num2}")

#Operacion de multiplicacion
elif opcion == "2":
    print(f"El resultado de la multiplicacion es: {num1 * num2}")

#Operacion de division
elif opcion == "3":
    if num2 != 0:
        print(f"El resultado de la division es: {num1 / num2}")
    else:
        print("Error no se puede dividir entre 0")

#Resultado del modulo
elif opcion == "4":
    print(f"El resultado del modulo es: {num1 % num2}")

#Operacion de suma de 3 numeros
elif opcion == "5":
    num3 = int(input("Escribe el tercer numero: "))
    print(f"El resultado de la suma de 3 digitos es: {num1 + num2 + num3}")

#Operacion libre que desee hacer el usuario
elif opcion == "6":
    print ("Escribe una operacion con la estructura deseada Ej: a + b - c || a * b + c / d")
    operacion = input("Operacion: ")
    #Comando reservado eval que convierte el texto en una operacion matematica 
    resultado = eval(operacion)
    print(f"El resultado de la operacion de varios digitos es: {resultado}")

#Si no corresponde a ninguna de las opciones
else:
    print("Operacion no valida, el numero ingresado no corresponde a ninguna opcion. ")



