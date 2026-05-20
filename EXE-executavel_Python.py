#Este programa gera autoEXE só instalando auto-py-to-exe e procurar o script
# Instale no Terminal: pip install auto-py-to-exe ou python -m auto_py_to_exe
#Site Youtube: https://www.youtube.com/shorts/NmMjwAbbfPg
import time
import webbrowser

print("carregando em 5 seg.....")
for _ in range(5):
    time.sleep(1)  # Espera 0.5 segundos
    print("🔴", end="", flush=True)
time.sleep(5)
url = "https://www.google.com"
webbrowser.open(url)
print("\n✅ Site aberto no navegador.")
