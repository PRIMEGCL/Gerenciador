from main import add_filme, mostrar_lista, remover_filme, buscar_filme, editar_filme


while True:
    try:
        es = int(input('Opcao: '))
    except ValueError:
        print('Apenas numeros!')
        
    if es == 1:
        add_filme()
    elif es == 2:
        mostrar_lista()
    elif es == 3:
        remover_filme()
    elif es == 4:
        buscar_filme()
    elif es == 5:
        editar_filme()