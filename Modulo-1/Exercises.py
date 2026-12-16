numero1 = int(input("Write an integer: "))
numero2 = int(input("Write another integer: "))

operacion = input(
    "Take an operation: addition, subtraction, division, multiplication: "
)

if operacion == "addition":
    resultado = numero1 + numero2
elif operacion == "subtraction":
    resultado = numero1 - numero2
elif operacion == "multiplication":
    resultado = numero1 * numero2
elif operacion == "division":
    if numero2 != 0:
        resultado = numero1 / numero2
    else:
        resultado = "You can't divide by 0"
else:
    resultado = "Operation invalid"

print(resultado)


