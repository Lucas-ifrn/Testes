n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
m = (n1 + n2) / 2

if(m >= 7.0):
    print("Sua média será de:","%.2f" % m)
    print("Aprovado")

elif(m >= 5.0 and m <=6.9):
    print("Sua média será de:","%.2f" % m)
    print("Recuperação")

elif(m < 5):
    print("Sua média será de:","%.2f" % m)
    print("Reprovado")