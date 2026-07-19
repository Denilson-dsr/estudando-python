
#f strings, serve pra formatar
#O "f" vem de format. Basicamente, você coloca um f antes das aspas da sua string, 
# e isso avisa ao Python: "Ei, fique atento! O que estiver dentro de chaves {} aqui não é apenas texto, é código Python".
nome = "Carlos"
idade = 25

# Sem f-string (antigo e trabalhoso)
print("Olá, meu nome é " + nome + " e eu tenho " + str(idade) + " anos.")

# Com f-string (limpo e moderno)
print(f"Olá, meu nome é {nome} e eu tenho {idade} anos.")

#METODO - FORMARTO = FORMAT(a, b, c)
#O Python vai encaixando os valores na ordem em que eles aparecem:
'''Python
nome = "Ana"
profissao = "Dev"

# Os valores de (nome, profissao) entram na ordem das chaves
print("Olá, meu nome é {} e eu sou {}.".format(nome, profissao))


Quando usar o .format() em vez da f-string?
Embora as f-strings sejam as queridinhas hoje em dia, o .format() ainda é útil quando:

O texto que você quer formatar vem de um lugar externo (como um arquivo ou banco de dados) e você só vai preencher os dados depois.

Você quer montar a frase em uma variável e só "injetar" os dados em outro momento do código.
'''

#coletar dados do usuario: input
nome1= input("qual o seu nome?")
print(f"o seu nome é {nome1}")


#a35 -  iremos falar de IF / elif / else:

entrada = input('VOCÊ QUER ENTRAR?')

if entrada == 'entrar':
    print('você entrou no sistema')
elif entrada == 'sair':
    print('você saiu do sitema')
else:
    print('você não digitou nem entrar nem sair')

