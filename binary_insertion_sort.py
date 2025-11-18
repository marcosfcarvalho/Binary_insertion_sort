numbers = [10,50,7,90,4,1]

def binary_search(lista, chave, inicio, fim):
    while inicio < fim:
        meio = (inicio + fim) // 2
        if lista[meio] < chave:
            inicio = meio + 1
        else:
            fim = meio
        
    return inicio
    
def binary_insertion_sort(lista):
    for i in range(1, len(lista)):
        chave = lista[i]
        j = binary_search(lista, chave, 0, i)
        # move os elementos para abrir espaço
        lista[j+1:i+1] = lista[j:i]
        lista[j] = chave
        print(lista)
        input("Pressione Enter para continuar...")
    return lista

numbers = binary_insertion_sort(numbers)
print("Sorted list:", numbers)

