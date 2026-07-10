import pandas as pd

def add_filme():
 df = pd.read_csv('lista.csv')
    
 nome = input('Novo do Filme')
 try:  
  duracao = int(input('Duracao do Filme:'))
 except ValueError:
     print('Apenas Numeros')
     exit()
 genero = input('Genero do Filme: ')
 
 dados_filme = {
     'Nome' : [nome],
     'Duracao' : [duracao],
     'Genero' : [genero]
 }
 nova_lista = pd.DataFrame(dados_filme)
 
 nova_lista.to_csv('lista.csv', mode="a", header=False, index=False)
 
 print('Lista Atualizada!')
 
def mostrar_lista():
    df = pd.read_csv('lista.csv')
    
    print(df)
    
def remover_filme():
    df = pd.read_csv('lista.csv')
    
    remover = input('Qual filme deseja remover? ')
    
    df = df[df['Nome'] != remover]
    
    df.to_csv('lista.csv', index=False)
    
    print('Filme removido!')
    
def buscar_filme():
    df = pd.read_csv('lista.csv')
    
    busca = input('Qual filme procura? ')
    
    resultado = df[df['Nome'] == busca]
    
    if resultado.empty:
        print('livro nao encontrado!')
    else:
        print(resultado)
        
def editar_filme():
    df = pd.read_csv('lista.csv')
    
    editar = input('Qual filmr deseja editar? ')
    
    novo_nome = input('Novo Filme: ')
    try:
        nova_duracao = int(input('Nova duracao: '))
    except ValueError:
        print('apenas numeros')
        
    novo_genero = input('Novo Genero: ')
    
    filme = df['Nome'] == editar
    
    df.loc[filme, 'Nome'] = novo_nome
    df.loc[filme, 'Duracao'] = nova_duracao
    df.loc[filme, 'Genero'] = novo_genero
    
    df.to_csv('lista.csv', index=False)
    
    print('Filme atualizado!')
    