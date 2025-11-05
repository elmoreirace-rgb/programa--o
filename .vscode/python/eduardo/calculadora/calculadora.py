while True:
       n1=float(input("qual é o primeiro numero? "))
       n2=float(input("qual é o segundo numero? "))
       print("1 para adição")
       print("2 para subtração")
       print("3 para multiplicação")
       print("4 para divisão")
       op=int(input("qual é a operação? "))
       if op==1:
         resposta=n1+n2
       elif op==2:
         resposta=n1-n2
       elif op==3:
        resposta=n1*n2
       elif op==4:
         resposta=n1/n2
       else:
         resposta="erro"
       print(resposta)
       denovo=input("denovo? (sim/não)").strip().lower()
       if denovo=="sim":
          print("---------------------------------------")
       elif denovo=="não":
          break
       else:
          print("erro")
          break