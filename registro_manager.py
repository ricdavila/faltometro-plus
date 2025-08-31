import os, json

ARQUIVO_REGISTRO = 'registros.json'

def carregar_registro():
    
    if os.path.exists(ARQUIVO_REGISTRO):
        with open(ARQUIVO_REGISTRO, 'r') as file:
            return json.load(file)
    else:
        registro_vazio = {"oi": "tudo bem"}
        with open(ARQUIVO_REGISTRO, 'w') as file:
            json.dump(registro_vazio, file, indent=4)
        return registro_vazio

def salvar_registro(registro):
    try:
        if os.path.exists(ARQUIVO_REGISTRO):
            with open(ARQUIVO_REGISTRO, 'w') as file:
                json.dump(registro, file, indent=4)
    except Exception as e:
        return Exception
    else:
        return True