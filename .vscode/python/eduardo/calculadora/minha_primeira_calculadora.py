denovo=int(2)
while denovo>1:
    n1=int(input('primeiro numero é:'))
    n2=int(input('segundo numero é:'))
    op=input('operação é:')

    match op:
         case'+':
            r=n1+n2
         case '-':
            r=n1-n2
         case '*':
            r=n1*n2
         case '/':
            r=n1/n2
         case '**':
             r=n1**n2
    print(r)