'''
lista = [5,2,9,1,7]
lista_ordenada = sorted(lista)
print(lista_ordenada)
'''

'''
low = menornumero da lista
high = low + 1
lista = [5,2,9,1,7]
lista_ordenada = sorted(lista)
x = alvo
'''

def busca_binaria(lista,x,low,high):
    while low <= high:
        mid = low + (high-low)//2
        if lista[mid] == x:
            return mid
        elif lista[mid] < x:
            low = mid + 1
        else:
            high = mid - 1
    return -1

lista_nova = [3,4,5,6,7,8,9]
alvo = 6
l = 0
h = len(lista_nova)-1

resultado = busca_binaria(lista_nova, alvo, l, h)

print(resultado)
if resultado != -1:
    print("Elemento esta presente no index" + str( resultado))
else:
    print("Index nao encontrado!")




