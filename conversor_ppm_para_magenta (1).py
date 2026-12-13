import sys
import os

def mudar_fundo_para_magenta(caminho_entrada, caminho_saida):
    """
    Lê um arquivo PPM (P6), remove comentários do GIMP no cabeçalho,
    procura pixels pretos (fundo) e os substitui por Magenta (#FF00FF).
    """
    try:
        with open(caminho_entrada, 'rb') as f:
            conteudo = f.read()
            
        # Lê o cabeçalho do PPM P6 ignorando comentários do GIMP (linhas com '#')
        linhas_cabecalho = []
        resto = conteudo
        
        while len(linhas_cabecalho) < 3:
            pos_newline = resto.find(b'\n')
            if pos_newline == -1:
                raise ValueError("Cabeçalho PPM inválido ou incompleto.")
                
            linha = resto[:pos_newline].strip()
            resto = resto[pos_newline+1:]
            
            # Ignora linhas vazias ou comentários (ex: # Created by GIMP version...)
            if not linha or linha.startswith(b'#'):
                continue
                
            linhas_cabecalho.append(linha)
            
        # Monta o cabeçalho limpo (P6, Dimensões, Valor Máximo) sem o comentário
        cabecalho_bytes = b'\n'.join(linhas_cabecalho) + b'\n'
        pixels_originais = resto
        
        pixels_modificados = bytearray()
        
        # Analisa os pixels de 3 em 3 bytes (R, G, B)
        for i in range(0, len(pixels_originais), 3):
            # Garante que temos 3 bytes para ler (evita erros no final do arquivo)
            if i + 2 < len(pixels_originais):
                r = pixels_originais[i]
                g = pixels_originais[i+1]
                b = pixels_originais[i+2]
                
                # Se o pixel for preto (ou quase preto, tolerância < 10 para o fundo)
                if r < 10 and g < 10 and b < 10:
                    # Substitui por Magenta (#FF00FF)
                    pixels_modificados.extend(b'\xff\x00\xff')
                else:
                    # Mantém o pixel da lua intacto
                    pixels_modificados.extend(bytes([r, g, b]))
                    
        # Salva o novo arquivo
        with open(caminho_saida, 'wb') as f_out:
            f_out.write(cabecalho_bytes)
            f_out.write(pixels_modificados)
            
        print(f"Sucesso! Imagem salva como: {caminho_saida}")

    except Exception as e:
        print(f"Ocorreu um erro: {e}")

if __name__ == "__main__":
    # Como usar:
    # Salve sua imagem original como 'lua.ppm' na mesma pasta deste script.
    arquivo_original = "atlas.ppm"
    arquivo_novo = "atlas1.ppm"
    
    if os.path.exists(arquivo_original):
        mudar_fundo_para_magenta(arquivo_original, arquivo_novo)
    else:
        print(f"Por favor, renomeie sua imagem original para '{arquivo_original}' e coloque na mesma pasta.")