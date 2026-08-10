## **Algoritmos e Estruturas de Dados II - Trabalho Prático (Parte II)**
Este repositório contém a implementação do Trabalho Prático - Parte II da disciplina de Algoritmos e Estruturas de Dados II. O projeto aborda a manipulação, geração de partições e ordenação externa de grandes volumes de dados em arquivos binários, utilizando a entidade Pokemon como base.

## **Funcionalidades**

- **Manipulação de Registros em Byte Format:** Serialização e desserialização direta da entidade Pokemon via módulo struct, garantindo tamanho fixo dos registros nos arquivos binários.
- **Método de Ordenação em Disco:** Implementação do Merge Sort Externo para classificação dos dados em arquivo.
- **Geração de Partições Ordenadas:** Utilização do algoritmo de Seleção por Substituição com min-heap e controle de registros congelados.
- **Intercalação de Partições:** Implementação do algoritmo de Intercalação Ótima.
- **Benchmarks e Métricas:** Testes automatizados com bases desordenadas de 1.000, 10.000, 100.000 e 500.000 registros, contabilizando o tempo de execução e total de comparações para exportação ao arquivo log_testes.txt.

## Estrutura do Código

- entidades.py: Contém a classe Pokemon formatada em bytes e com operadores de comparação sobre o atributo id.
- algoritmos.py: Implementação dos métodos de ordenação externa (merge_sort, selecao_por_substituicao e intercalacao_otima).
- main.py: Script principal de automação que executa a geração de dados, coleta de tempos/comparações e registro em log.
