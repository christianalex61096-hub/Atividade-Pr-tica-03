# Exercício 3 - Conversor de Temperatura

print("Unidades disponíveis: C, F, K")
temp = float(input("Digite a temperatura: "))
origem = input("Unidade de origem (C/F/K): ").upper()
destino = input("Converter para (C/F/K): ").upper()

if origem == "C":
    kelvin = temp + 273.15
elif origem == "F":
    kelvin = (temp - 32) * 5/9 + 273.15
elif origem == "K":
    kelvin = temp
else:
    print("Unidade de origem inválida!")
    exit()

if destino == "C":
    resultado = kelvin - 273.15
elif destino == "F":
    resultado = (kelvin - 273.15) * 9/5 + 32
elif destino == "K":
    resultado = kelvin
else:
    print("Unidade de destino inválida!")
    exit()

print(f"Resultado: {resultado:.2f} {destino}")
