print('\nMédia de produtos por Funcionários')
print(40*"=")

try:
    total_produtos = float(input('vendido: '))
    vendedores = int(input('Qtd de vendedores: '))
    media = total_produtos / vendedores

except Exception as e: #    'e' é uma variavel que eu crie
    print(f'Erro inesperado!!! {e}')

else:
    print(40*"=")
    print(f'Média: {media}')

finally:
    print(f'operação finalizada!')

print('\n programa emcerrado')
