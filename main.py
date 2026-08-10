import os
import time
import random
import shutil
from entidades import Pokemon
from algoritmos import merge_sort, selecao_por_substituicao, intercalacao_otima

TAMANHOS_BASE = [1000, 10000, 100000, 500000]
ARQUIVO_LOG = "log_testes.txt"
NOME_POKEMONS_EXEMPLO = ["Pikachu", "Charizard", "Bulbasaur", "Squirtle", "Mewtwo", "Gengar", "Lucario", "Eevee"]

def gerar_base_desordenada(nome_arquivo, qtd_registros):
    print(f"Gerando base desordenada com {qtd_registros} registros em '{nome_arquivo}'...")
    
    ids = list(range(1, qtd_registros + 1))
    random.shuffle(ids)
    
    with open(nome_arquivo, "wb") as f:
        for idx in ids:
            nome = random.choice(NOME_POKEMONS_EXEMPLO)
            poder = random.randint(100, 1000)
            p = Pokemon(idx, nome, poder)
            f.write(p.to_bytes())

def registrar_log(mensagem):
    print(mensagem)
    with open(ARQUIVO_LOG, "a", encoding="utf-8") as f:
        f.write(mensagem + "\n")

def inicializar_log():
    with open(ARQUIVO_LOG, "w", encoding="utf-8") as f:
        f.write("TESTES - ORDENACAO EXTERNA\n")
        f.write(f"Executado em: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")

def exibir_amostragem_base(nome_arquivo, mensagem, limite=10):
    """Le e imprime ate 'limite' registros de um arquivo binario para amostragem."""
    if not os.path.exists(nome_arquivo):
        print(f"[{mensagem}] Arquivo {nome_arquivo} nao encontrado.")
        return

    print(f"\n--- {mensagem} (Amostra de ate {limite} registros) ---")
    registros_lidos = 0
    with open(nome_arquivo, "rb") as f:
        while registros_lidos < limite:
            b = f.read(Pokemon.TAMANHO_REGISTRO)
            if not b:
                break
            poke = Pokemon.from_bytes(b)
            print(f"  {poke}")
            registros_lidos += 1
    
    # Calcula o total real do arquivo
    tamanho_total = os.path.getsize(nome_arquivo)
    total_registros = tamanho_total // Pokemon.TAMANHO_REGISTRO
    print(f"Total de registros no arquivo: {total_registros}\n")

def main():
    inicializar_log()
    
    for tamanho in TAMANHOS_BASE:
        registrar_log("-" * 60)
        registrar_log(f"INICIANDO TESTES PARA BASE DE {tamanho} REGISTROS")
        registrar_log("-" * 60)
        
        arq_original = f"base_original_{tamanho}.dat"
        arq_cenario_a = f"base_cenario_a_{tamanho}.dat"
        arq_cenario_b = f"base_cenario_b_{tamanho}.dat"
        
        # 1. GERAÇÃO DA BASE DESORDENADA
        gerar_base_desordenada(arq_original, tamanho)
        
        # EXIBE A BASE DESORDENADA ORIGINAL (Amostra)
        exibir_amostragem_base(arq_original, f"BASE ORIGINAL DESORDENADA ({tamanho} itens)")
        
        shutil.copyfile(arq_original, arq_cenario_a)
        
        # 2. CENÁRIO A: MERGE SORT
        registrar_log(f"Iniciando Merge Sort...")
        inicio = time.time()
        comp_a = merge_sort(arq_cenario_a)
        fim = time.time()
        tempo_a = fim - inicio
        
        registrar_log(f"Concluido.")
        registrar_log(f"Tempo de Execucao: {tempo_a:.4f} segundos")
        registrar_log(f"Comparacoes realizadas: {comp_a}")
        
        # EXIBE O RESULTADO DO CENÁRIO A (Amostra)
        exibir_amostragem_base(arq_cenario_a, f"CENARIO A: BASE ORDENADA VIA MERGE SORT ({tamanho} itens)")
        
        # 3. CENÁRIO B: SELEÇÃO POR SUBSTITUIÇÃO + INTERCALAÇÃO ÓTIMA
        registrar_log(f"Iniciando Selecao por Substituicao...")
        inicio_b = time.time()
        
        if tamanho <= 10000:
            memoria_simulada = 10
        elif tamanho == 100000:
            memoria_simulada = 1000
        else:
            memoria_simulada = 5000
            
        particoes = selecao_por_substituicao(arq_original, tam_memoria=memoria_simulada)
        registrar_log(f"Quantidade de particoes geradas: {len(particoes)}")
        
        registrar_log(f"Iniciando Intercalacao Otima...")
        comp_b = intercalacao_otima(particoes, arq_saida=arq_cenario_b, num_caminhos=3)
        
        fim_b = time.time()
        tempo_b = fim_b - inicio_b
        
        registrar_log(f"Concluido.")
        registrar_log(f"Tempo Total (Geracao + Intercalacao): {tempo_b:.4f} segundos")
        registrar_log(f"Comparacoes na intercalacao: {comp_b}")
        
        # EXIBE O RESULTADO DO CENÁRIO B (Amostra)
        exibir_amostragem_base(arq_cenario_b, f"CENARIO B: BASE ORDENADA VIA SUBSTITUIcAO + INTERCALAcAO ({tamanho} itens)")
        
        # LIMPEZA DOS ARQUIVOS GERADOS NA RODADA
        for arq in [arq_original, arq_cenario_a, arq_cenario_b]:
            if os.path.exists(arq):
                os.remove(arq)
                
        registrar_log("\n")

    registrar_log("=" * 60)
    registrar_log("CONCLUIDO COM SUCESSO!")
    registrar_log("=" * 60)

if __name__ == "__main__":
    main()