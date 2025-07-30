from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from resources import *
from util import *
import time, logging

log_format = '%(asctime)s:%(levelname)s:%(filename)s:%(message)s'

logging.basicConfig(filename='Bot-Pedido-Novo.log',
                    filemode='a',
                    level=logging.DEBUG,
                    format=log_format)

navegador = conectar_e_logar()
logging.info("Conectado e logado com sucesso.")
WAIT = WebDriverWait(navegador, 10)

def esperar_e_encontrar(by, value):
    el = WAIT.until(EC.visibility_of_element_located((by, value)))
    time.sleep(0.3)
    return el

def DLL(navegador):
    esperar_e_encontrar(By.XPATH, "//*[@id='produto_div']/div[1]/a").click()
    esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_2']").click()
    logging.info("Pedido DLL iniciado.")

    select_element = esperar_e_encontrar(By.ID, "passo_3_quantidade_produto")
    Select(select_element).select_by_value(get_ini("dados", "QuantidadePDC"))
    time.sleep(1)
    logging.info(f"Quantidade de PDC selecionada: {get_ini('dados', 'QuantidadePDC')}")

    for i in range(int(get_ini("dados", "QuantidadePDC"))):
        select_element = esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_complemento{i}")
        Select(select_element).select_by_visible_text("PayGo Dedicado Cliente Windows")
        time.sleep(1)

        select_element = esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_atributo{i}")
        Select(select_element).select_by_visible_text("PINPad OUTROS - Cliente ou empresa de terceiro")
        time.sleep(1)

    esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_3']").click()

def ControlPay(navegador, get_ini):
    esperar_e_encontrar(By.XPATH, "//*[@id='produto_div']/div[2]/a").click()
    esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_2']").click()
    logging.info("Pedido Control Pay iniciado.")

    select_element = esperar_e_encontrar(By.ID, "passo_3_quantidade_produto")
    Select(select_element).select_by_value(get_ini("dados", "QuantidadePDC"))
    time.sleep(2)
    logging.info(f"Quantidade de PDC selecionada: {get_ini('dados', 'QuantidadePDC')}")

    for i in range(int(get_ini("dados", "QuantidadePDC"))):
        select_element = esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_complemento{i}")
        Select(select_element).select_by_visible_text("Paygo Windows Client")
        time.sleep(1)

        select_element = esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_atributo{i}")
        Select(select_element).select_by_visible_text("PINPad OUTROS - Cliente ou empresa de terceiro")
        time.sleep(1)

    esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_3']").click()

def Android(navegador, get_ini):
    esperar_e_encontrar(By.XPATH, "//*[@id='produto_div']/div[1]/a").click()
    esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_2']").click()
    logging.info("Pedido Android iniciado.")

    select_element = esperar_e_encontrar(By.ID, "passo_3_quantidade_produto")
    Select(select_element).select_by_value(get_ini("dados", "QuantidadePDC"))
    time.sleep(1)
    logging.info(f"Quantidade de PDC selecionada: {get_ini('dados', 'QuantidadePDC')}")

    for i in range(int(get_ini("dados", "QuantidadePDC"))):
        select_element = esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_complemento{i}")
        Select(select_element).select_by_visible_text("PayGo Dedicado Cliente Android")
        time.sleep(1)

        select_element = esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_atributo{i}")
        Select(select_element).select_by_visible_text("PINPad OUTROS - Cliente ou empresa de terceiro")
        time.sleep(1)

    esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_3']").click()

def Windows(navegador, get_ini):
    esperar_e_encontrar(By.XPATH, "//*[@id='produto_div']/div[2]/a").click()
    esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_2']").click()
    logging.info("Pedido Windows iniciado.")

    select_element = esperar_e_encontrar(By.ID, "passo_3_quantidade_produto")
    Select(select_element).select_by_value(get_ini("dados", "QuantidadePDC"))
    time.sleep(1)
    logging.info(f"Quantidade de PDC selecionada: {get_ini('dados', 'QuantidadePDC')}")

    for i in range(int(get_ini("dados", "QuantidadePDC"))):
        select_element = esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_complemento{i}")
        Select(select_element).select_by_visible_text("Paygo Windows Client")
        time.sleep(1)

        select_element = esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_atributo{i}")
        Select(select_element).select_by_visible_text("PINPad OUTROS - Cliente ou empresa de terceiro")
        time.sleep(1)

    esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_3']").click()

def Smart_Pos(navegador, get_ini):
    esperar_e_encontrar(By.XPATH, "//*[@id='produto_div']/div[3]/a").click()
    esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_2']").click()
    logging.info("Pedido Smart Pos iniciado.")

    select_element = esperar_e_encontrar(By.ID, "passo_3_quantidade_produto")
    Select(select_element).select_by_value(get_ini("dados", "QuantidadePDC"))
    time.sleep(1)
    logging.info(f"Quantidade de PDC selecionada: {get_ini('dados', 'QuantidadePDC')}")

    for i in range(int(get_ini("dados", "QuantidadePDC"))):
        select_element = esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_complemento{i}")
        Select(select_element).select_by_visible_text("POS TEF Client Android")
        time.sleep(1)

        select_element = esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_atributo{i}")
        Select(select_element).select_by_visible_text("POS GERTEC GPOS 780")
        time.sleep(1)

    esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_3']").click()

esperar_e_encontrar(By.XPATH, "//a[@id='sidebar_main_toggle']").click()
esperar_e_encontrar(By.XPATH, "//a[contains(@href, '/pedido/cadastro')]/ancestor::li[@class='branch']").click()
esperar_e_encontrar(By.XPATH, "//a[contains(@href, '/pedido/cadastro')]").click()
esperar_e_encontrar(By.XPATH, "//*[@id='passo_1_select_politica']").click()

if get_ini("dados", "Produto") in ["DLL", "Control Pay", "Android"]:
    esperar_e_encontrar(By.XPATH, "//*[@id='passo_1_select_politica']/option[3]").click()
elif get_ini("dados", "Produto") in ["Windows", "Smart Pos"]:
    esperar_e_encontrar(By.XPATH, "//*[@id='passo_1_select_politica']/option[4]").click()

esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_1']").click()

produto = get_ini("dados", "Produto")
if produto == "DLL":
    DLL(navegador)
    Estabelecimento(navegador, get_ini)
    Adquirente(navegador, get_ini)
elif produto == "Control Pay":
    ControlPay(navegador, get_ini)
    Estabelecimento(navegador, get_ini)
    Adquirente(navegador, get_ini)
elif produto == "Android":
    Android(navegador, get_ini)
    Estabelecimento(navegador, get_ini)
    Adquirente(navegador, get_ini)
elif produto == "Windows":
    Windows(navegador, get_ini)
    Estabelecimento(navegador, get_ini)
    Adquirente(navegador, get_ini)
elif produto == "Smart Pos":
    Smart_Pos(navegador, get_ini)
    Estabelecimento(navegador, get_ini)
    Adquirente(navegador, get_ini)

navegador.find_element(By.XPATH, "//*[@id='form_passo_4']/nav/ul/li[2]/a").click()
time.sleep(3)

navegador.find_element(By.XPATH, "//*[@id='finalizar_pedido_enviar']").click()
time.sleep(5)
logging.info("Pedido enviado com sucesso.")
