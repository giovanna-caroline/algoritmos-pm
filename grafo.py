def ache_no_custos_mais_baixo(custos):
  custo_mais_baixo=float('inf') #variavel local pq esta no def, so vem quando é chamada.
  no_custo_mais_baixo=None
  for no in custos:
    custo=custos[no]
    if custo<custo_mais_baixo and no not in processados:
      custo_mais_baixo=custo
      no_custo_mais_baixo=no
  return no_custo_mais_baixo

def distancia_filmes(A,B):
  distancia=math.s8rt((A[0]-B[0])**2+(A[1]-B[1])**2)
  return distancia
distancia_p_f4.append(distancia_filmes(f3,f1))
print(distancia_p_f4)

grafo={}#variavel global pq está liberada para usar
grafo['inicio']={}
grafo['inicio']['A']=6
grafo['inicio']['B']=2
print(grafo['inicio'].values())
grafo['A']={}
grafo['A']['fim']=1
grafo['B']={}
grafo['B']['A']=3
grafo['B']['fim']=5
grafo['fim']={}
print(grafo)

infinito=float('inf')
print(infinito)
custos={}
custos['A']=6
custos['B']=2
custos['fim']=infinito
pais={}
pais['A']='inicio'
pais['B']='inicio'
pais['fim']=None
processados=[]
no=ache_no_custos_mais_baixo(custos)
while no is not None:
  custo=custos[no]
  vizinhos=grafo[no]
  for n in vizinhos.keys():
    novo_custo=custo+vizinhos[n]
    if custos[n]>novo_custo:
      custos[n]=novo_custo
      pais[n]=no
  processados.append(no)
  no=ache_no_custos_mais_baixo(custos)
  print(pais)

import
f1=[2,8]
f2=[3,3]
f3=[7,5]
f4=[5,7]
menor=distancia_filmes(f1,f4):
distancia_p_f4=[]
distancia_p_f4.append(menor)
print(distancia_p_f4)