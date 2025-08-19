def ler_e_gravar_arquivo_modificado():
    nome_arquivo = input("Digite o nome do arquivo que deseja ler (ex: exemplo.txt): ")

    try:
        # Tenta abrir e ler o conteúdo do arquivo informado
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            conteudo = arquivo.read()

        # Modifica o conteúdo (exemplo: converte para letras minúsculas)
        conteudo_modificado = conteudo.lower()

        # Define o nome do novo arquivo
        novo_arquivo = "modificado_" + nome_arquivo

        # Grava o conteúdo modificado no novo arquivo
        with open(novo_arquivo, 'w', encoding='utf-8') as arquivo_saida:
            arquivo_saida.write(conteudo_modificado)

        print(f" Arquivo '{novo_arquivo}' criado com sucesso!")

    except FileNotFoundError:
        print(" Erro: O arquivo não foi encontrado.")
    except PermissionError:
        print(" Erro: Permissão negada para ler ou escrever no arquivo.")
    except Exception as e:
        print(f" Ocorreu um erro inesperado: {e}")

# Executa a função
ler_e_gravar_arquivo_modificado()