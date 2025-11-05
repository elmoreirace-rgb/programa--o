import random
ppt=[1,2,3]
print("pedra, papel e tessoura")

while True:
    robo=random.choice(ppt)
    print("---------------------------------")
    print("1 para pedra")
    print("2 para papel")
    print("3 para tessoura")
    print("---------------------------------")
    print("4 para fechar")
    j=int(input("qual é sua escolha? "))
    
    if j>=1 and j<=3:
        je=j
    elif j<1 or j>4:
        print("erro")
        break

    else:
        break

    if je==robo:
        print("empate")
    elif je==1 and robo==2:
        print("perdeu")
        print(f"o robô escolheu {robo}")
    elif je==2 and robo==1:
        print("ganhou")
        print(f"o robô escolheu {robo}")
    elif je==2 and robo==3:
        print("perdeu")
        print(f"o robô escolheu {robo}")
    elif je==3 and robo==2:
        print("ganhou")
        print(f"o robô escolheu {robo}")
    elif je==3 and robo==1:
        print("perdeu")
        print(f"o robô escolheu {robo}")
    elif je==1 and robo==3:
        print("ganhou")
        print(f"o robô escolheu {robo}")
    elif j>robo:
        print("erro")
    else:
        print("COMO!!!"*100)