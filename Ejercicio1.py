#progrma conversor de pesos colombianos a  dolar, euro y peso chileno
dolar = 3290.75
euro = 3763.00
peso_chileno = 3.60

print("BIENVENIDO AL CONVERTIDOR DE DIVISAS")

print("Ingrese su nombre")

nombre=input()
print("Bienvenido", nombre)
print("ingrese la cantidad de pesos colombianos (COP) que desea convertir")
cantidad_cop = float(input())
conversion_dolar = cantidad_cop / dolar
conversion_euro = cantidad_cop / euro
conversion_chileno = cantidad_cop / peso_chileno
print(f"Dólares: {conversion_dolar:.2f}")
print(f"Euros: {conversion_euro:.2f}")
print(f"Pesos Chilenos: {conversion_chileno:.2f}")

