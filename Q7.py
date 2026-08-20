salAtual = int(input("Digite seu salário atual: "))
tempServ = int(input("Digite o seu tempo de serviço: "))

if(tempServ < 2):
    calc = salAtual * 0.05
    salNovo = salAtual + calc
    print(f"O seu novo salário será de R$ {salNovo}")

elif(tempServ >=2 and tempServ <= 5):
    calc = salAtual * 0.1
    salNovo = salAtual + calc
    print(f"O seu novo salário será de R$ {salNovo}")

elif(tempServ > 5):
    calc = salAtual * 0.15
    salNovo = salAtual + calc
    print(f"O seu novo salário será de R$ {salNovo}")
