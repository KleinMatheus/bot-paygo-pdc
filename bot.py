from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from resources import *

import time, os

navegador = webdriver.Chrome() 

navegador.get("https://web.ntkonline.com.br/usuario/login")

navegador.maximize_window()

load_dotenv()
login = os.environ.get('LOGIN')
senha = os.environ.get('SENHA')

if login is None or senha is None:
    raise ValueError("Variáveis de ambiente LOGIN e/ou SENHA não estão definidas.")

navegador.find_element("id", "login").send_keys(login)
navegador.find_element("id", "senha").send_keys(senha)

acessar = navegador.find_element(By.XPATH, "//form[@id='formulario_login']//button")
acessar.click()

time.sleep(5)

TresBarras = navegador.find_element(By.XPATH, "//a[@id='sidebar_main_toggle']")
TresBarras.click()

Inventario = navegador.find_element(By.XPATH, "//ul[@id='treeview']//li[text()='Inventário']")
Inventario.click()

Consulta = navegador.find_element(By.XPATH, "//ul[@id='treeview']//li[text()='Consulta']")
Consulta.click()

Niveis = navegador.find_element(By.XPATH, "//a[contains(@href, 'inventario/consulta/personalizada-niveis')]")
Niveis.click()

time.sleep(2)

ConsultaCnpj = navegador.find_element(By.XPATH, "//*[@id='filter_cnpj_cpf']").send_keys(get_ini('dados', 'CNPJ'))
time.sleep(5)

ConsultaCnpjClick = navegador.find_element("id", "ui-id-3")
ConsultaCnpjClick.click()

time.sleep(10)
