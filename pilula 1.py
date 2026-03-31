def ValidarSenha(senha):
    if len(senha) < 8:
        return 'Senha inválida, muito curta'
    
    temNumero = False
    temMaiuscula = False

    for c in senha:
        if c == '':
            return 'Senha inválida, não pode conter espaços'
        if c >= '0' and c <= '9':
            temNumero = True
        if c >= 'A' and c <= 'z':
            temMaiuscula = True
    if not temNumero:
        return 'Senha inválida, não tem números'

    if not temMaiuscula:
        return 'Senha inválida, não tem letras maiusculas'


#main

senha = input('Digite sua senha: ')
print (ValidarSenha(senha))