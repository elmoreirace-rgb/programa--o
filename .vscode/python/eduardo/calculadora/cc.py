denovo=int(2)
while denovo>1:
    raio=int(input('qual é o raio:'))
    pi=float(input("qual é o valor de pi:"))
    op=input("+ para circuferência e - para semicircuferência:")
    match op:
        case "+":
            res=2*pi*raio
        case '-':
            res=2*pi*raio/2
    print(res)