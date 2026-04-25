from pyfiglet import figlet_format

# Gera a arte ASCII
t = figlet_format("HAPPY EASTER", font="standard")

# Define a largura interna do quadro
largura = 80 
border = "=" * largura

# Imprime o quadro com os caracteres de canto corretos
print("╔" + border + "╗")

for line in t.split("\n"):
    if line.strip(): # Evita processar linhas vazias que o figlet pode gerar
        print("║" + line.center(largura) + "║")

print("╚" + border + "╝")