
for i in range(3):
    print('\nMédia de produtos por Funcionários')
    print(40*"=")

    try:
        total_produtos = float(input('vendido: '))
        vendedores = int(input('Qtd de vendedores: '))

        media = total_produtos / vendedores
        print(f'Média: {media}')

    except Exception as e: #    'e' é uma variavel que eu crie
        print(f'Erro inesperado!!! {e}')



