def validar_grupo(texto):
    tamanho = texto.strip()
    if tamanho == None:
        return (None,"preencha o campo corretamente")
    
    try:
         tamanho = int(tamanho)
    except ValueError: 
            return (None,"o valor precisa ser um inteiro")

    if not 1 <= tamanho <= 8:
         return (None,'intervalo inválido')

    return (tamanho, None)

    """Recebe texto. Devolve (tamanho, None) ou (None, mensagem)."""
    # 1. Substitua o pass pela sua validação.




def filtrar_oficinas(oficinas, tamanho):
    disponiveis = []

    for oficina in oficinas:
         if oficina[['aberta']] == True:
              if oficina[['vagas']] <= tamanho:
                   disponiveis.append(oficina)
              
    return disponiveis


# 4. Explique uma decisão. Complete os comentários abaixo.
# Trecho que decide a inclusão:
#  if oficina[['aberta']] == True:
#           if oficina[['vagas']] <= tamanho
# Robótica e Cinema para um grupo de 4 pessoas:
# robótica entra porque aberto é True e em cinema é False ent a oficina de cinema não está disponível
# Se precisasse sobrar uma vaga após acomodar o grupo (regra e resultado):
# a regra seria que para o grupo realizar a oficina a quantidade de vagas disponíveis tem que ser tamanho + 1. Para um grupo de 4 pessoas só apareceria a oficina de fotografia.
