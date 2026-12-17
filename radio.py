def localizar(faixas, codigo):
    """Recebe o código exato. Devolva o registro ou None."""
    for x in faixas:
        if x['codigo'] == codigo:
            return x
    return None


def minutos_restantes(faixas):
    total = 0 
    for i in faixas:
        if i['tocada'] == False:
            total = total + i['minutos']
    return total


def registrar(faixas, texto):
    """Recebe o texto digitado. Devolva vazio, inexistente, repetida ou ok."""
    codigo = texto.strip().upper()
    if codigo == '':
        return "VAZIO"
    for i in faixas:
        if i['tocada'] == True:
            return 'repetido'
        i['tocada'] = True
        return "ok"
    return "INEXISTENTE"


# Explique sua decisão nos três espaços a seguir.
# 1. Trecho que distingue as duas gravações de “Maré”: porque as duas tem o mesmo nome com codigos diferentes
#
# 2. Total após o primeiro envio e motivo: depois de tocar a primeira sobra 7 minutos
#
# 3. Se a rádio marcasse a primeira gravação de mesmo título (faixa e conta): ia marcar a primeira que tivesse esse nome
#
