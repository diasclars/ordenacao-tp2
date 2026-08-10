import os
import heapq
from entidades import Pokemon

# MERGE SORT

def merge_sort(arq_dados):
    if not os.path.exists(arq_dados):
        print(f"Erro: O arquivo {arq_dados} não existe.")
        return 0

    tam_memoria = 10000  
    particoes = []
    comparacoes = 0
    
    with open(arq_dados, "rb") as f_in:
        idx_particao = 0
        while True:
            bloco = []
            for _ in range(tam_memoria):
                b = f_in.read(Pokemon.TAMANHO_REGISTRO)
                if not b:
                    break
                bloco.append(Pokemon.from_bytes(b))
            
            if not bloco:
                break
                
            bloco.sort()
            
            nome_part = f"temp_item1_{idx_particao}.dat"
            particoes.append(nome_part)
            with open(nome_part, "wb") as f_out:
                for p in bloco:
                    f_out.write(p.to_bytes())
            idx_particao += 1

    if not particoes:
        return 0

    ponteiros = [open(p, "rb") for p in particoes]
    heap = []

    for i, p_arq in enumerate(ponteiros):
        b = p_arq.read(Pokemon.TAMANHO_REGISTRO)
        if b:
            p = Pokemon.from_bytes(b)
            heapq.heappush(heap, (p.id, i, p))

    with open(arq_dados, "wb") as f_out:
        while heap:
            comparacoes += 1
            _, idx, menor_p = heapq.heappop(heap)
            f_out.write(menor_p.to_bytes())

            b = ponteiros[idx].read(Pokemon.TAMANHO_REGISTRO)
            if b:
                proximo_p = Pokemon.from_bytes(b)
                heapq.heappush(heap, (proximo_p.id, idx, proximo_p))

    for f in ponteiros:
        f.close()
    for arq in particoes:
        os.remove(arq)

    return comparacoes


# SELEÇÃO POR SUBSTITUIÇÃO

def selecao_por_substituicao(arq_entrada, tam_memoria=6):

    if not os.path.exists(arq_entrada):
        return []

    particoes_geradas = []
    num_particao = 0
    f_in = open(arq_entrada, "rb")

    heap_memoria = []

    for _ in range(tam_memoria):
        dados = f_in.read(Pokemon.TAMANHO_REGISTRO)

        if not dados:
            break
        p = Pokemon.from_bytes(dados)
        heapq.heappush(heap_memoria, (False, p.id, p))

    ultimo_gravado = -1

    while heap_memoria:
        if all(item[0] for item in heap_memoria):

            num_particao += 1

            heap_memoria = [
                (False, item[1], item[2])
                for item in heap_memoria
            ]

            heapq.heapify(heap_memoria)

            ultimo_gravado = -1

        nome_particao = f"particao_{num_particao}.dat"

        if nome_particao not in particoes_geradas:
            particoes_geradas.append(nome_particao)

        congelado, _, pokemon = heapq.heappop(heap_memoria)

        with open(nome_particao, "ab") as saida:
            saida.write(pokemon.to_bytes())

        ultimo_gravado = pokemon.id

        novo = f_in.read(Pokemon.TAMANHO_REGISTRO)

        if novo:

            prox = Pokemon.from_bytes(novo)

            congelar = prox.id < ultimo_gravado

            heapq.heappush(
                heap_memoria,
                (congelar, prox.id, prox)
            )

    f_in.close()

    return particoes_geradas


# INTERCALAÇÃO ÓTIMA

def intercalacao_otima(particoes, arq_saida, num_caminhos=3):
    if not particoes:
        return 0
        
    fila_arquivos = []
    for arq in particoes:
        heapq.heappush(fila_arquivos, (os.path.getsize(arq), arq))
        
    contador_temp = 0
    comparacoes = 0

    n = len(fila_arquivos)
    if n > 1 and (n - 1) % (num_caminhos - 1) != 0:
        primeira_rodada_reg = (n - 1) % (num_caminhos - 1) + 1
    else:
        primeira_rodada_reg = num_caminhos

    while len(fila_arquivos) > 1:
        caminhos_atuais = []
        
        qtd_puxar = primeira_rodada_reg if contador_temp == 0 else num_caminhos
        qtd_puxar = min(qtd_puxar, len(fila_arquivos))
        
        for _ in range(qtd_puxar):
            _, nome = heapq.heappop(fila_arquivos)
            caminhos_atuais.append(nome)
        
        if len(fila_arquivos) == 0:
            nome_saida_rodada = arq_saida
        else:
            nome_saida_rodada = f"intercalado_temp_{contador_temp}.dat"
            contador_temp += 1

        ponteiros = [open(arq, "rb") for arq in caminhos_atuais]
        f_out = open(nome_saida_rodada, "wb")
        heap_intercalacao = []

        for i, f in enumerate(ponteiros):
            b = f.read(Pokemon.TAMANHO_REGISTRO)
            if b:
                p = Pokemon.from_bytes(b)
                heapq.heappush(heap_intercalacao, (p.id, i, p))

        while heap_intercalacao:
            comparacoes += 1
            _, idx, menor_p = heapq.heappop(heap_intercalacao)
            f_out.write(menor_p.to_bytes())

            b = ponteiros[idx].read(Pokemon.TAMANHO_REGISTRO)
            if b:
                proximo_p = Pokemon.from_bytes(b)
                heapq.heappush(heap_intercalacao, (proximo_p.id, idx, proximo_p))

        f_out.close()
        for f in ponteiros: f.close()
        for arq in caminhos_atuais:
            if os.path.exists(arq): os.remove(arq)
                
        if nome_saida_rodada != arq_saida:
            heapq.heappush(fila_arquivos, (os.path.getsize(nome_saida_rodada), nome_saida_rodada))
                
    return comparacoes