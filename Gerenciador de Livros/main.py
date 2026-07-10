import pandas as pd

def add_user():
 nome = input('Nome do Livro: ')
 try:
    data = int(input('Data publicada: '))
 except ValueError:
    print('Digite Apenas Numeros!')
    exit()
 autor = input('Nome do Autor: ')


 dados_livro = {
    'Nome' : [nome],
    'Data' : [data],
    'Autor' : [autor]
 }
 
 nova_lista = pd.DataFrame(dados_livro)
 
 nova_lista.to_csv('lista.csv', mode="a", index=False, header=False)
 
 
 print('Livro Adcionado!')
 
def ver_lista():
    df = pd.read_csv('lista.csv')
    
    print(df)
    
def buscar_livro():
    df = pd.read_csv('lista.csv')
    
    buscar = input('Busque o livro pelo nome: ')
    
    resultado = df[df['Nome'] == buscar]
    
    if resultado.empty:
        print('Livro nao encontrado')
    else:
        print(resultado)


def deletar_livro():
    df = pd.read_csv('lista.csv')
    
    remover = input('Deletar Livro: ')
    
    df = df[df['Nome'] != remover]
    
    df.to_csv('lista.csv', index=False)
    
    print('Livro removido com sucesso!')
    
def editar_livro():
    df = pd.read_csv('lista.csv')
    
    editar = input('Qual livro deseja editar? ')
    
    novo_nome = input('Novo Nome: ')
    nova_data = int(input('Nova Data: '))
    novo_autor = input('Novo autor: ')
    
    
    livro = df['Nome'] == editar
    
    df.loc[livro, 'Nome'] = novo_nome
    df.loc[livro, 'Data'] = nova_data
    df.loc[livro, 'Autor'] = novo_autor
    
    if not livro.any:
        print('Livro nao encontrado!')
        return
    
    df.to_csv('lista.csv', index=False)
    
    
def Mostrar_livros():
    df = pd.read_csv('lista.csv')
    
    print(df.shape[0])
Mostrar_livros()
    
    
    
    
    



