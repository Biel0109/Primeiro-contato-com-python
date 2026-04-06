equipe = {"Ana": [6000, 4.5], "Beto": [3000, 2.0], "Carla": [8000, 5.0]}

vendedor = input('escreva o vendedor a ser analisado:')
if vendedor in equipe:
    dados = equipe[vendedor]
    vendas = dados[0]
    notas = dados [1]
    if vendas >= 5000 and notas >= 4.0:
        bônus = input(f"Parabéns, o {vendedor} é um funcionário de ouro, gostaria de calcular o bônus?")
        if bônus == 'sim':
            print(f"o bônus do(a) {vendedor} é {vendas * 0.10}")
        else:  
            print('bônus não solicitado')
    elif vendas >= 5000:
        print("Parabéns, ótmas vendas, mas a nota precisa melhorar")
    elif notas>= 4.0:
        print('Parabéns, ótima nota, mas suas vendas precisam melhorar') 
    else:
        print(f"o {vendedor} não atingiu nenhuma meta ainda")
else:
    print('vendedor não encontrado')



        
