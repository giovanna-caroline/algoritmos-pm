novoarr=[]
for i in range(1,101):
    novoarr.append (i)

escolha=int(input("Digite um número:"))
menor=0
maior=len(novoarr)-1
meio=(maior+menor)//2
while menor<=maior:
  chute=novoarr[meio]
  if chute==escolha:
        print ("Achei")
        break
    elif chute<escolha:
        menor=meio
        meio=(menor+maior)//2
        print("aqui")
        else:
          maior=meio
          meio(menor+maior)//2
          print("la")