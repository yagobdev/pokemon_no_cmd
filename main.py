import pickle
from pokemon import *
from pessoas import *

def escolher_pokemon_inicial(player):

    pikachu = PokemonEletrico('Pikachu', level=1)
    charmander = PokemonFogo('Charmander', level=1)
    squirtle = PokemonAgua('Squirtle', level=1)

    print('Escolha um Pokemon abaixo: ')
    print('1 --', pikachu)
    print('2 --', charmander)
    print('3 --', squirtle)

    while True:
        escolha = int(input('Escolha seu Pokemon: '))

        if escolha == 1:
            player.capturar(pikachu)
            break
        elif escolha == 2:
            player.capturar(charmander)
            break
        elif escolha == 3:
            player.capturar(squirtle)
            break
        else:
            print('Escolha inválida!')

def salvar_jogo(player):
    try:
        with open('database.db', 'wb') as arquivo:
            pickle.dump(player, arquivo)
            print('Jogo salvo com sucesso!')
    except Exception as e:
        print('Error ao salvar o jogo:')
        print(e) 

def carregar_jogo(): # Removemos o parâmetro 'player'
    try:
        with open('database.db', 'rb') as arquivo:
            # Precisamos guardar o que foi carregado em uma variável
            player_carregado = pickle.load(arquivo) 
            print('Load feito com sucesso!')
            return player_carregado # E então retornar ela
    except Exception as e:
        print('Save não encontrado!')
        return None # Retorna None se não achar o save     


if __name__ == '__main__':
    print('-------------------------------------')
    print('Bem-vindo ao \'Pokemon\' RPG de terminal!')
    print('-------------------------------------')

    # Guardamos o retorno da função na variável 'player'
    player = carregar_jogo() 

    if not player: # Se o player for 'None' (não encontrou save), ele cria um novo
        nome = input('Qual é o seu nome? ')
        player = Player(nome)
        print(f'Olá {nome} esse é um mundo habitado por pokemons, a partir de agora sua missão é se tornar um MESTRE DOS POKEMONS!!!')
        print('Capture o máximo de Pokemons e lute com seus inimigos.')

        player.mostrar_dinheiro()
        if player.pokemons:
            print('Já vi que você tem alguns Pokemons')
            player.mostrar_pokemons()
        else:
            print('Você não tem nenhum Pokemon, terá que escolher um')
            escolher_pokemon_inicial(player)
        print('Pronto, com posse de Pokemon(s) você irá enfrentar seu primeiro arqui-rival: GARY, O EXTERMINADOR')
        gary = Inimigo(nome='Gary', pokemons={PokemonAgua('Squirtle', level=1)})
        player.batalhar(gary)
        salvar_jogo(player)


while True:
    print('-------------------------------------')
    print('O que deseja fazer?')
    print('0 -- Sair e salvar o jogo')
    print('1 -- Explorar pelo o mundão a fora!')
    print('2 -- Lutar com o inimigo.')
    print('3 -- Mostrar quantos reais eu tenho')
    print('4 -- Mostrar Pokeagenda')
    escolha = input('Escolha: ')
    
    if escolha == '0':
        print('Fechando e salvando o game...')
        salvar_jogo(player)
        break
    elif escolha == '1':
        player.explorar()
    elif escolha == '2':
        inimigo_aleatorio = Inimigo()
        player.batalhar(inimigo_aleatorio)
    elif escolha == '3':
        player.mostrar_dinheiro()
    elif escolha == '4':
        player.mostrar_pokemons()
    else:
        print('Escolha inválida!')        
