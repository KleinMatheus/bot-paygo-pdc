from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from resources import *
from util import *
import time
import sys

logger = configurar_logger('pedido_novo', 'Bot-Pedido-Novo.log')

navegador = conectar_e_logar()
logger.info("Conectado e logado com sucesso.")
WAIT = WebDriverWait(navegador, 10)

def esperar_e_encontrar(by, value):
    try:
        el = WAIT.until(EC.visibility_of_element_located((by, value)))
        time.sleep(0.3)
        return el
    except Exception as e:
        logger.error(f"Erro ao localizar elemento {value}: {e}", exc_info=True)
        raise

def DLL(navegador):
    logger.info("Iniciando pedido DLL.")
    esperar_e_encontrar(By.XPATH, "//*[@id='produto_div']/div[1]/a").click()
    esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_2']").click()

    select_element = esperar_e_encontrar(By.ID, "passo_3_quantidade_produto")
    quantidade = get_ini("dados", "QuantidadePDC")
    Select(select_element).select_by_value(quantidade)
    logger.info(f"Quantidade de PDC selecionada: {quantidade}")
    time.sleep(1)

    for i in range(int(quantidade)):
        Select(esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_complemento{i}")).select_by_visible_text("PayGo Dedicado Cliente Windows")
        time.sleep(2)
        Select(esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_atributo{i}")).select_by_visible_text("PINPad OUTROS - Cliente ou empresa de terceiro")
        time.sleep(2)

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

logger.info(f"Iniciando processo de cadastro de pedido para o CNPJ: {get_ini('dados', 'CNPJ')}")
esperar_e_encontrar(By.XPATH, "//a[@id='sidebar_main_toggle']").click()
esperar_e_encontrar(By.XPATH, "//a[contains(@href, '/pedido/cadastro')]/ancestor::li[@class='branch']").click()
esperar_e_encontrar(By.XPATH, "//a[contains(@href, '/pedido/cadastro')]").click()
esperar_e_encontrar(By.XPATH, "//*[@id='passo_1_select_politica']").click()

produto = get_ini("dados", "Produto")

if produto in ["DLL", "Control Pay", "Android"]:
    esperar_e_encontrar(By.XPATH, "//*[@id='passo_1_select_politica']/option[3]").click()
elif produto in ["Windows", "Smart Pos"]:
    esperar_e_encontrar(By.XPATH, "//*[@id='passo_1_select_politica']/option[4]").click()

esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_1']").click()

try:
    if produto == "DLL":
        DLL(navegador)
    elif produto == "Control Pay":
        ControlPay(navegador, get_ini)
    elif produto == "Android":
        Android(navegador, get_ini)
    elif produto == "Windows":
        Windows(navegador, get_ini)
    elif produto == "Smart Pos":
        Smart_Pos(navegador, get_ini)
    else:
        logger.warning(f"Produto desconhecido: {produto}")
        sys.exit(1)

    logger.info("Produto configurado com sucesso.")

    Estabelecimento(navegador, get_ini)
    Adquirente(navegador, get_ini)

    logger.info("Etapas Estabelecimento e Adquirente finalizadas.")

    esperar_e_encontrar(By.XPATH, "//*[@id='form_passo_4']/nav/ul/li[2]/a").click()
    time.sleep(2)

    logger.info("Finalizando pedido...")
    esperar_e_encontrar(By.XPATH, "//form//button[contains(normalize-space(), 'Gravar e enviar')]").click()
    time.sleep(2.5)
    logger.info("Pedido enviado com sucesso.")

except Exception as e:
    logger.error(f"Erro durante execução do pedido: {e}", exc_info=True)
    navegador.quit()
    sys.exit(1)

navegador.quit()