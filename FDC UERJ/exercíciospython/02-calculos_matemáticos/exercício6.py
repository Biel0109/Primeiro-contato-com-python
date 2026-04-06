vendas_vendedores = {"Gabriel": 10000 ,
                     "Pedro" : 4000 ,
                     "Sophia" : 6000}

vendedor = input('Digite aqui o seu vendedor').strip()
if vendedor in vendas_vendedores:
    vendas = vendas_vendedores[vendedor]
    if vendas >= 5000:
        checar_bonus = input('o vendedor tem direito a bonûs, quer calcular?') .strip()
        if checar_bonus == 'sim':
              print(f"O bônus do(a) {vendedor} é {vendas * 0.10} ")
        else:
              print('bônus não solicitado')
    else:
         print('O vendedor não tem direito a bônus')
else:
     print('Vendedor não encontrado')
             
        

        
        
        
    