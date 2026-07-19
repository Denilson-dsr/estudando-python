#a15 - comentario - .py indica que é arquivo python
print("hello mundo") #a16
''' Docstring = 3 aspas que delimita um comentario a longo linhas''' #a17
#argumento está dentro do ( ) sep = separador,  O que tiver no = " x ". separa o caracter #a18
print(1,2, sep = ' ', end = "\n") # end = "\n") quebra de linha
 

# string é texto dentro de aspas print("texto") #a19

print( type("denilson")) #indentifica o tipo do caracter 
#int=  inteiro | float=0,1  | boolean = verdade / falso                 #a20 / #a21
print(10==10)
print(10==9)    #a21

# Só pode contatenar(juntar) dados do mesmo tipo   #a22
print(int('1')+1) #adicionar o tipo do dado antes do parentes muda o tipo do dado #a22

#exercio da aula 25
nome = 'Luiz Otávio'
sobrenome = 'Miranda'
idade = 18
ano_nascimento = 2022 - idade
maior_de_idade = idade >= 18
altura_metros = 1.80

print('Nome:', nome)
print('Sobrenome:', sobrenome)
print('Idade:', idade)
print('Ano de nascimento:', ano_nascimento)
print('É maior de idade?', maior_de_idade)
print('Altura em metros:', altura_metros)
