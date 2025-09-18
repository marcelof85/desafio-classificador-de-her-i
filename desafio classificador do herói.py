
# Se XP for menor do que 1.000 = Ferro
# Se XP for entre 1.001 e 2.000 = Bronze
# Se XP for entre 2.001 e 5.000 = Prata
# Se XP for entre 5.001 e 7.000 = Ouro
# Se XP for entre 7.001 e 8.000 = Platina
# Se XP for entre 8.001 e 9.000 = Ascendente
# Se XP for entre 9.001 e 10.000= Imortal
# Se XP for maior ou igual a 10.001 = Radiante

# Ao final deve se exibir uma mensagem:
# "O Herói de nome **{nome}** está no nível de **{nivel}**"



nome_heroi = input("Digite o nome do herói: ")

xp = int(input("Digite quanto de XP tem seu herói: ").strip())

def classificação_heroi():
    if xp <= 1000:
        return "Ferro"
    elif 1000 < xp <= 2000:
        return "Bronze"
    elif 2000 < xp <= 5000:
        return "Prata"
    elif 5000 < xp <= 7000:
        return "Ouro"
    elif 7000 < xp <= 8000:
        return "Platina"
    elif 8000 < xp <= 9000:
        return "Ascendente"
    elif 9000 < xp <= 10000:
        return "Imortal"
    elif xp > 10000:
        return "Radiante"
    else:
        print("meu amigo, XP precisa ser um numero.... começa de novo vai")

print(f"O herói de nome {nome_heroi} está no nível {classificação_heroi()}")
    