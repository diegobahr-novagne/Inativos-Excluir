import os
import time
from datetime import date
os.environ['WDM_SSL_VERIFY'] = '0'
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- CONFIGURAÇÕES INICIAIS ---

# URL do site
URL_LOGIN = "https://lemitti.com/auth/login"
URL_UPLOAD_PAGINA = "https://lemitti.com/tenants/754954466/users"

# Credenciais de login (use variáveis de ambiente para mais segurança)
USUARIO = "diego.bahr@novagne.com.br"
SENHA = "Dieba1111@@@@@"

# Pasta onde o arquivo de retorno será salvo
PASTA_DOWNLOAD = r"C:\Users\die-bahr\Downloads"

# Garante que a pasta de download exista
if not os.path.exists(PASTA_DOWNLOAD):
    os.makedirs(PASTA_DOWNLOAD)

# --- CONFIGURAÇÃO DO NAVEGADOR (CHROME) ---

# Configurações do Chrome para definir a pasta de download padrão
chrome_options = webdriver.ChromeOptions()
prefs = {
    "download.default_directory": PASTA_DOWNLOAD,
    "download.prompt_for_download": False, # Desativa a pergunta sobre onde salvar
    "download.directory_upgrade": True,
    "safebrowsing.enabled": True
}
chrome_options.add_experimental_option("prefs", prefs)

# Inicializa o serviço do Chrome e o driver usando o webdriver-manager
# Isso baixa e configura o driver automaticamente
service = ChromeService(executable_path=ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)

print("Navegador iniciado com sucesso.")

try:
    # --- 1. FAZER LOGIN (CÓDIGO ATUALIZADO) ---
    print(f"Acessando a página de login: {URL_LOGIN}")
    driver.get(URL_LOGIN)

    # Espera explícita: aguarda até 10 segundos para o campo de e-mail estar presente
    wait = WebDriverWait(driver, 10)
    
    # Usando os seletores que encontramos no HTML
    print("Localizando os campos de e-mail, senha e o botão de login.")
    campo_usuario = wait.until(EC.presence_of_element_located((By.ID, "email")))
    campo_senha = driver.find_element(By.ID, "password")
    botao_login = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

    print("Preenchendo credenciais...")
    campo_usuario.send_keys(USUARIO)
    campo_senha.send_keys(SENHA)

    print("Procurando e fechando o banner de cookies, se existir...")
    try:
        # Espera no máximo 5 segundos pelo botão de aceitar cookies e clica nele
        # A classe 'cc-dismiss' é muito comum para este tipo de banner.
        botao_aceitar_cookies = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.CLASS_NAME, "cc-dismiss"))
        )
        botao_aceitar_cookies.click()
        print("Banner de cookies fechado.")
        # Pequena pausa para a animação do banner sumir
        time.sleep(1)
    except Exception:
        # Se o botão não for encontrado em 5 segundos, o script assume que ele não existe e continua
        print("Banner de cookies não encontrado. Continuando...")
    
    print("Localizando o botão de login...")
    botao_login = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    
    print("Realizando login...")
    botao_login.click() # Agora este clique deve funcionar!

    time.sleep(5)  # Espera um pouco para garantir que a página carregue após o login

    # --- 2. NAVEGAR E ENVIAR O ARQUIVO ---
    wait.until(EC.presence_of_element_located((By.ID, "lemit-username"))) 
    print("Login realizado com sucesso.")

    print(f"Navegando para a página de upload: {URL_UPLOAD_PAGINA}")
    driver.get(URL_UPLOAD_PAGINA)
finally:
    # --- 6. FECHAR O NAVEGADOR ---
    # É importante sempre fechar o driver para liberar os recursos.
    print("Fechando o navegador.")
    driver.quit()