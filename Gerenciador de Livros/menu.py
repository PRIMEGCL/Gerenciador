from main import add_user, ver_lista, buscar_livro, deletar_livro, editar_livro, Mostrar_livros

while True:
    
 try:
    escolha = int(input('Opcao: '))
 except ValueError():
    print('Apenas numeros!')
 if escolha == 1:
   add_user()
 elif escolha == 2:
   ver_lista()
 elif escolha == 3:
   buscar_livro()
 elif escolha == 4:
   deletar_livro()
 elif escolha == 5:
   editar_livro()
 elif escolha == 6:
   Mostrar_livros()
 continue


