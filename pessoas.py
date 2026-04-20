import random


from pokemon import *

NOMES = [
        'Yago', 'Marcos', 'Regina', 'Yara', 'João', 'Ash', 'Gary'
    ]

POKEMON = [
    PokemonFogo('Charmander'),
    PokemonFogo('Flareon'),
    PokemonFogo('Charmeleon'),
    PokemonEletrico('Pikachu'),
    PokemonEletrico('Raichu'),
    PokemonAgua('Squirtle'),
    PokemonAgua('Magikarp'),

]


class Pessoa:

    def __init__(self, nome=None, pokemons=[], dinheiro=100):

        if nome:
            self.nome = nome
        else:
            self.nome = random.choice(NOMES)       

        self.pokemons = pokemons

        self.dinheiro = dinheiro

    def __str__(self):
        return self.nome
    
    def mostrar_pokemons(self):
        if self.pokemons:
            print(f'Pokemons de {self}: ')    
            for index, pokemon in enumerate(self.pokemons):
                print(f"{index} -- {pokemon}")
        else:
            print(f'{self} está sem Pokemons!')        

    def escolher_pokemon(self): 
        if self.pokemons:
            pokemon_escolhido = random.choice(list(self.pokemons))
            print(f'{self} escolheu {pokemon_escolhido}!')                                  
            return pokemon_escolhido                                       
        else:
            print('ERROR: Esse jogador não possui nenhum Pokemon para ser escolhido!')                 

    def mostrar_dinheiro(self):
        print(f'Você possui R${self.dinheiro}')

    def ganhar_dinheiro(self, quantidade):
            self.dinheiro += quantidade
            print(f'Você ganhou R${quantidade}')

    def batalhar (self, pessoa):
        print(f'{self} iniciou uma batalha com {pessoa}')

        pessoa.mostrar_pokemons()
        pokemon_inimigo = pessoa.escolher_pokemon()

        pokemon = self.escolher_pokemon()

        if pokemon and pokemon_inimigo:
            while True:
                vitoria = pokemon.atacar(pokemon_inimigo)
                if vitoria:
                    print(f'{self} ganhou a batalha!')
                    self.ganhar_dinheiro(pokemon_inimigo.level * 100)
                    break
                vitoria_inimiga = pokemon_inimigo.atacar(pokemon)
                if vitoria_inimiga:
                    print(f'{pessoa} ganhou a batalha!')
                    break
        else:
            print('Batalha cancelada!')    
        

class Player(Pessoa):
    tipo = 'player'
    def capturar(self, pokemon):
        self.pokemons.append(pokemon)
        print(f'{self} capturou {pokemon}!')
        self.mostrar_pokemons()

    def escolher_pokemon(self):
        self.mostrar_pokemons()

        if self.pokemons:
            while True:
                escolha = input('Escolha seu Pokemon: ')
                try:
                    escolhas = int(escolha)
                    pokemon_escolhido = self.pokemons[escolhas]
                    print(f'{pokemon_escolhido} eu escolho você!')
                    return pokemon_escolhido
                except:
                    print('Escolha Inválida')
        else:
            print('ERROR: Esse jogador não possui nenhum Pokemon para ser escolhido!')
    
    def explorar(self):
        if random.random() <= 0.3:
            pokemon = random.choice(POKEMON)
            print(f'Um Pokemon selvagem apareceu: {pokemon}')
            
            escolha = input(f'Deseja capturar {pokemon}? (s/n) ')
            if escolha == 's':
                if random.random() <= 0.5:
                    self.capturar(pokemon)
                else:
                    print(f'{pokemon} fugiu, que pena!!!')        
            elif escolha == 'n':
                print('OK, boa viagem!')
            else:
                print('Escolha inválida!')
        else:
            print('Essa exploração não deu em nada')    

class Inimigo(Pessoa):
    tipo = 'inimigo'    
    def __init__(self, nome=None, pokemons=None):
        pokemons_aleatorios = []
        if not pokemons_aleatorios:
            for i in range(random.randint(1, 6)):
                pokemons_aleatorios.append(random.choice(POKEMON))
            super().__init__(nome=nome, pokemons=pokemons_aleatorios)
        else:
            super().__init__(nome=nome, pokemons=pokemons)
     

           

