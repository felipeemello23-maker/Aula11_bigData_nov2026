 # executar por 3 vezes
for i in range(3):
    print('\nMédia de produtos por Funcionários')
    print(40*"=")

    try:
        total_produtos = float(input('vendido: '))
        vendedores = int(input('Qtd de vendedores: '))

        media = total_produtos / vendedores
        print(f'Média: {media}')

    except (ValueError, ZeroDivisionError):
        print('\nErro!! Não digite letras nem zero para vendedores ')

    except KeyboardInterrupt:
     print('\nProgama encerrado pelo usuário ') 
