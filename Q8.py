altura = float(input("Digite a sua altura: ")) 
peso = float(input("Digite o seu peso: "))
imc = peso/(altura**2)

if(imc < 18.5):
    print("Seu IMC será de:","%.2f" % imc)
    print("Abaixo do peso")

if(imc >=18.5 and imc <= 24.9):
    print("Seu IMC será de:","%.2f" % imc)
    print("Peso normal")

if(imc >= 25.0):
    print("Seu IMC será de:","%.2f" % imc)
    print("Sobrepeso")