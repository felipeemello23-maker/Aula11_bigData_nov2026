# print('\nMédia de produtos por Funcionários')
# print(40*"=")

# try:
#     total_produtos = float(input('vendido: '))
#     vendedores = int(input('Qtd de vendedores: '))

#     media = total_produtos / vendedores
#     print(f'Média: {media}')

# except ValueError:
#     print(f'\nErro!!! Informe apenas números...')

    #___________________________________________________________________________________

# print('\nMédia de produtos por Funcionários')
# print(40*"=")

# try:
#     total_produtos = float(input('vendido: '))
#     vendedores = int(input('Qtd de vendedores: '))

#     if vendedores != 0:
#         media = total_produtos / vendedores


#     media = total_produtos / vendedores
#     print(f'Média: {media}')

# except ValueError:
#     print(f'\nErro!!! Informe apenas números...')

# except ZeroDivisionError:
#     print('\n Erro!!! Qtd de vendedores não pode ser zero')


#____________________________________________________________________________________________


# print('\nMédia de produtos por Funcionários')
# print(40*"=")

# try:
#     total_produtos = float(input('vendido: '))
#     vendedores = int(input('Qtd de vendedores: '))

#     media = total_produtos / vendedores
#     print(f'Média: {media}')

# except (ValueError, ZeroDivisionError):  #aqui foi m
#     print('\nErro!! Não digite letras nem zero para vendedores ')

 #_____________________________________________________________________________________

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
   print('\nProgama encerrado pelo usuário ')  # errro dando o comando ctrl c


