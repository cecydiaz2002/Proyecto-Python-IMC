# Programa que calcula el Índice de Masa Corporal (IMC)
# Captura los datos del usuario desde el teclado

# Datos personales (texto)
nombre = input("Ingresa tu nombre: ")
apellido_paterno = input("Ingresa tu apellido paterno: ")
apellido_materno = input("Ingresa tu apellido materno: ")

# Datos numéricos con conversión de tipo (casting)
edad = int(input("Ingresa tu edad: "))
peso = float(input("Ingresa tu peso en kg: "))
estatura = float(input("Ingresa tu estatura en metros: "))

# Cálculo del IMC: peso / estatura^2
imc = peso / (estatura ** 2)

# Mostrar resultados
print("\n--- Resultados ---")
print(f"Nombre: {nombre} {apellido_paterno} {apellido_materno}")
print(f"Edad: {edad} años")
print(f"Tu IMC es: {imc:.2f}")
# Clasificación del IMC
if imc < 18.5:
    categoria = "Bajo peso"
elif imc < 25:
    categoria = "Peso normal"
elif imc < 30:
    categoria = "Sobrepeso"
else:
    categoria = "Obesidad"

print(f"Categoría: {categoria}")