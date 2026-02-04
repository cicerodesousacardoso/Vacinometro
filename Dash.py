import pandas as pd
import os

# Função para garantir que todas as colunas esperadas estão presentes no DataFrame
def garantir_colunas(df, colunas_esperadas):
    for coluna in colunas_esperadas:
        if coluna not in df.columns:
            df[coluna] = 0
    return df

# Lista das colunas esperadas para Faixa Etária
colunas_faixa_etaria_esperadas = [
    'Município', 'Menor de 1 ano', '1 ano', '2 anos', '3 anos', '4 anos',
    '5 a 6 anos', '7 a 14 anos', '15 a 59 anos', '60 anos e mais', 'Total'
]

# Lista das colunas esperadas para Imunobiológicos
colunas_imunobiologicos_esperadas = [
    'Município', 'Imunobiológico', 'Quantidade'
]

# Função para ler arquivos CSV de um diretório e garantir as colunas esperadas
def ler_arquivos_csv(diretorio, colunas_esperadas):
    dfs = []
    if not os.path.isdir(diretorio):
        raise FileNotFoundError(f"O diretório '{diretorio}' não existe.")
    else:
        arquivos = [f for f in os.listdir(diretorio) if f.endswith('.csv')]
        if not arquivos:
            raise FileNotFoundError(f"O diretório '{diretorio}' não contém arquivos CSV.")
        else:
            for arquivo in arquivos:
                caminho_arquivo = os.path.join(diretorio, arquivo)
                try:
                    print(f"Lendo arquivo: {caminho_arquivo}")
                    df = pd.read_csv(caminho_arquivo, encoding='latin1')  # Ajuste a codificação se necessário
                    df = garantir_colunas(df, colunas_esperadas)
                    dfs.append(df)
                except Exception as e:
                    print(f"Erro ao ler o arquivo '{arquivo}': {e}")
    if not dfs:
        raise ValueError(f"Nenhum DataFrame foi carregado do diretório '{diretorio}'.")
    return pd.concat(dfs, ignore_index=True)

# Diretórios dos arquivos CSV
faixa_etaria_dir = 'D:/Dados Vacina/Faixa Etária'
imunobiologicos_dir = 'D:/Dados Vacina/Imunobiológicos'

# Ler arquivos CSV e garantir as colunas esperadas
faixa_etaria_df = ler_arquivos_csv(faixa_etaria_dir, colunas_faixa_etaria_esperadas)
imunobiologicos_df = ler_arquivos_csv(imunobiologicos_dir, colunas_imunobiologicos_esperadas)

# Mostrar as primeiras linhas dos DataFrames combinados
print("Faixa Etária DataFrame:")
print(faixa_etaria_df.head())

print("Imunobiológicos DataFrame:")
print(imunobiologicos_df.head())

# Aqui você pode adicionar mais código para processar ou visualizar os DataFrames
