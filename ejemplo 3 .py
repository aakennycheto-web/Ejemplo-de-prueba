rublos = int(input("Ingresa el monto en rublos"))
tasa_cambio = float(input("Ingresa la Tasa de cambio a USD"))

resultado = rublos / tasa_cambio

print("Resultado de conversion", round(resultado, 2))