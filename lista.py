def Lista_compras (adicionar_lista):
  # parte de adicionar 
  produtos = input("listar produtos de compra: ")
  adicionar_lista.append(produtos)
  
  #parte de remover
  remover = input("remover qual produto da lista?")
  if remover in adicionar_lista:
    adicionar_lista.remove(remover)

  return adicionar_lista
  
lista_final =[]
resultado = Lista_compras(lista_final,)
print(f"Sua lista:" , *resultado)
    