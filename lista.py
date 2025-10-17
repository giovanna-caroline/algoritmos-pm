#lista=[3,1,-1,0,4,10]
import random
lista = [random.randint(-10,10) for i in range(101)]


def encontra_maior(array):
  maior=array [0]
  for i in range(len(array)):
    if array[i]>maior:
      maior=array [i]
      pos_maior=i
      return pos_maior

def encontra_pos_maior(array):
  '''
     esta função encontrar a posição do maior elemento de um array
  '''
  maior=array [0]
  pos_maior=0
  for i in range(len(array)):
    if array[i]>maior:
      maior=array [i]
      pos_maior=i
  return pos_maior

def ordenacao_selecao(array):
    lista_ord=[]
    while len(array)>0:
      elemento= array.pop(encontra_pos_maior(array))
      lista_ord.append(elemento)
    return lista_ord

print(lista)
print(ordenacao_selecao(lista))