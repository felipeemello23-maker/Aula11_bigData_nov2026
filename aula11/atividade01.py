print('\nValor do Saque')
print(50*"=")


try:    
    saldo  = 1000
    valor_minimo = 10
    valor_saque = float(input('Informe o valor que deseja sacar: '))
    saldo = saldo - valor_saque
    final = saldo
except Exception as e:
    print(f'Erro inesperado!!! {e}')
else:
        
    if saldo < valor_minimo:
        print('Operação negada!!!\nSaldo insuficiente!!')

    elif valor_saque < valor_minimo:
        print('Minimo de saque não atingido!\nValor precisa ser a partir de R$ 10,00')
    
    else:
        saldo -= valor_saque
        print(f'Seu saque foi no valor de R$:{valor_saque}\nSeu saldo agora é de R$:{final}')

finally: 
    print('Operação encerrada')










