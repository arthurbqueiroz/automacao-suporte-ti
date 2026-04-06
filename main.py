import platform
import psutil
import socket
import json
from datetime import datetime

def get_size(bytes, suffix="B"):
    """
    Escala bytes para um formato legível (Ex: 1024 para 1KB)
    """
    factor = 1024
    for unit in ["", "K", "M", "G", "T", "P"]:
        if bytes < factor:
            return f"{bytes:.2f}{unit}{suffix}"
        bytes /= factor

def coletar_dados_sistema():
    """
    Acessa as APIs do Sistema Operacional para extrair informações 
    de rede, hardware e software.
    """
    try:
        print("[+] Coletando informações do sistema...")
        
        info = {}
        # Informações da Máquina
        info["Hostname"] = socket.gethostname()
        info["IP_Interno"] = socket.gethostbyname(socket.gethostname())
        info["SO"] = f"{platform.system()} {platform.release()} (v{platform.version()})"
        info["Arquitetura"] = platform.machine()
        
        # Informações de Hardware
        info["Processador"] = platform.processor()
        memoria = psutil.virtual_memory()
        info["RAM_Total"] = get_size(memoria.total)
        
        # Timestamp da coleta
        info["Data_Coleta"] = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        
        return info

    except Exception as e:
        print(f"[-] Erro ao coletar dados: {e}")
        return None

def salvar_relatorio(dados):
    """
    Exporta o dicionário de dados para um arquivo JSON formatado.
    O nome do arquivo é dinâmico baseado no Hostname coletado.
    """
    if not dados:
        return
    
    nome_arquivo = f"relatorio_{dados['Hostname']}.json"
    
    try:
        with open(nome_arquivo, "w", encoding="utf-8") as f:
            json.dump(dados, f, indent=4, ensure_ascii=False)
        print(f"[!] Relatório salvo com sucesso: {nome_arquivo}")
    except IOError as e:
        print(f"[-] Erro ao salvar arquivo: {e}")

if __name__ == "__main__":
    print("--- Assistente de Inventário de TI ---")
    dados_maquina = coletar_dados_sistema()
    
    if dados_maquina:
        # Exibe no terminal para conferência
        for chave, valor in dados_maquina.items():
            print(f"{chave}: {valor}")
            
        salvar_relatorio(dados_maquina)