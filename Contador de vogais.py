import unicodedata
#Removendo acentos
def remover_acentos(texto):
    return ''.join(c for c in unicodedata.normalize('NFD', texto) if unicodedata.category(c) != 'Mn'
    )

def contador(texto):
    vogais = 'aeiou'
    texto = texto.lower()
    texto = remover_acentos(texto)  #chamando função
    return sum(1 for letra in texto if letra in vogais)

texto = input('Digite uma frase: ')
quantidade = contador(texto)
print(f'A quantidade de vogal é: {quantidade}')
