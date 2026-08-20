tc = float(input("Digite uma temperatura em graus celsius: "))

if(tc < 100):
    print("Baixa")

elif(tc >= 100 and tc <= 150):
    print("Normal")

elif(tc > 150):
    print("Temperatura Alta")