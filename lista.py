import os
os.system("cls")

# list() -> Cria uma lista vazia
lista = list() # cria um alista vazia ou 'lista = []'
print(lista)

# append() -> insere um elemento no final da lista
lista = list()
lista.append("Fiap")
lista.append(45)
lista.append(56.88)
lista.append(True)
elem = input("Elemento: ")
lista.append(elem)
print(lista)

# insert(posição, elemento) - insere um elemento em uma posição da lista
lista = ["Fiap", 45, 5.5, "Python", False]
print(lista)
lista.insert(2, "Novo")
print(lista)

# pop(<índice>) - remove um elemento atravéz do índice da lista
lista = ["Fiap", 45, 5.5, "Python", False]
print(lista)
removido = lista.pop() # remove o último. Caso coloque algum índice maior que temos ele n mexe no útimo que nem insert ele da erro
print(lista)
print(removido)

# remove(elemento) - remove um elemento da lista
lista = ["Fiap", 45, 5.5, "Python", False]
print(lista)
lista.remove("Python") # caso coloque algum elemento que não esteja na lista, vai dar erro
print(lista)

# index(elemento) - retorna o índice
lista = ["Fiap", 45, 5.5, "Python", False]
print(lista)
indice = lista.index("Fiap") # caso coloque algum elemento que não esteja na lista, vai dar erro
print("Indice: ", indice)

# count(elemento) - Conta quantos elementos específicos existem
lista = ["Fiap", 45, 5.5, "Python", False, 45]
print(lista)
qtd = lista.count("Python") # caso coleque algum elemento que não esteja na lista vai dar resultado 0 pois, não existe
print("Quantidade: ", qtd)

if lista.count("Fiap") == 0:
    print("Fiap não está na lista")
else:
    print(f"Fiap está na posição {lista.index("Fiap")}")