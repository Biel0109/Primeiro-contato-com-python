taxa_cambio = {"Dólar" : 5.00 ,
                "Euro" : 6.00 , 
                "Libra" : 6.50}

Modea_a_comprar = input('digite o nome da moeda que deseja comprar').strip()
if Modea_a_comprar in taxa_cambio:
    valor_a_converter = taxa_cambio[Modea_a_comprar] 
    real = float(input('informe o valor em $ a ser gasto')) 
    valor_final = real/valor_a_converter
    (print(f"o valor convertido de real para{Modea_a_comprar} é {valor_final:.2f}"))
else:
    print('não trabalhamos com tal moeda.')
