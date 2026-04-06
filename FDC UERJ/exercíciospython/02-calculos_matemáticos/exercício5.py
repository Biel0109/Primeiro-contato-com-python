estoque = {"teclado" : 150.00 ,
            "mouse" : 100.00 , 
            "monitor" : 800.00} 

Produto = input('selecione o produto:') .strip()

if Produto in estoque:
    preço = estoque[Produto]
    print(f"o produto está em estoque e custa {preço}")
    mudar_preço = input('gostaria de alterar o preço?') .strip ()
    if mudar_preço == ('sim'):
         novo_valor = float(input('digite o novo valor'))
         estoque[Produto] = novo_valor
         print(f"O valor foi alterado! o novo valor do {Produto} é {estoque[Produto]}")
    else:
         print('Valor mantido')
else:
     print ('produto não encontrado')


