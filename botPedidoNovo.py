from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException, StaleElementReferenceException
from resources import *
from util import *
import time
import sys

logger = configurar_logger('pedido_novo', 'Bot-Pedido-Novo.log')

navegador = conectar_e_logar()
logger.info("Conectado e logado com sucesso.")
WAIT = WebDriverWait(navegador, 15)

def esperar_e_encontrar(by, value, timeout=15): 
    try: 
        el = WebDriverWait(navegador, timeout).until( EC.element_to_be_clickable((by, value)) )
        time.sleep(0.5) 
        return el 
    except Exception as e: 
        logger.error(f"Erro ao localizar elemento {value}: {e}", exc_info=True) 
        raise


def DLL(navegador):
    logger.info("Iniciando pedido DLL.")
    esperar_e_encontrar(By.XPATH, "//*[@id='produto_div']/div[1]/a").click()
    esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_2']").click()
    logger.info("Pedido DLL iniciado.")
    time.sleep(1)

    try:
        select_element = esperar_e_encontrar(By.ID, "passo_3_quantidade_produto")
        quantidade = get_ini("dados", "QuantidadePDC")
        Select(select_element).select_by_value(quantidade)
        logger.info(f"Quantidade de PDC selecionada: {quantidade}")
        time.sleep(2)

        for i in range(int(quantidade)):
            Select(esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_complemento{i}")).select_by_visible_text("PayGo Dedicado Cliente Windows")
            
            Select(esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_atributo{i}")).select_by_visible_text("PINPad OUTROS - Cliente ou empresa de terceiro")
            time.sleep(2)

        esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_3']").click()
    except (NoSuchElementException, TimeoutException, ElementClickInterceptedException, StaleElementReferenceException) as e:
        logger.warning(f"Falha no cadastro de quantidade de PDC: {e}", exc_info=True)
        sys.exit(1) 

def ControlPay(navegador, get_ini):
    esperar_e_encontrar(By.XPATH, "//*[@id='produto_div']/div[2]/a").click()
    esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_2']").click()
    logger.info("Pedido Control Pay iniciado.")
    time.sleep(1)

    try:
        select_element = esperar_e_encontrar(By.ID, "passo_3_quantidade_produto")
        Select(select_element).select_by_value(get_ini("dados", "QuantidadePDC"))
        time.sleep(2)
        logger.info(f"Quantidade de PDC selecionada: {get_ini('dados', 'QuantidadePDC')}")

        for i in range(int(get_ini("dados", "QuantidadePDC"))):
            select_element = esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_complemento{i}")
            Select(select_element).select_by_visible_text("Paygo Windows Client")
            time.sleep(2)

            select_element = esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_atributo{i}")
            Select(select_element).select_by_visible_text("PINPad OUTROS - Cliente ou empresa de terceiro")
            time.sleep(1)

        esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_3']").click()
    except (NoSuchElementException, TimeoutException, ElementClickInterceptedException, StaleElementReferenceException) as e:
        logger.warning(f"Falha no cadastro de quantidade de PDC: {e}", exc_info=True)
        sys.exit(1) 

def Android(navegador, get_ini):
    esperar_e_encontrar(By.XPATH, "//*[@id='produto_div']/div[1]/a").click()
    esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_2']").click()
    logger.info("Pedido Android iniciado.")
    time.sleep(1)

    try:
        select_element = esperar_e_encontrar(By.ID, "passo_3_quantidade_produto")
        Select(select_element).select_by_value(get_ini("dados", "QuantidadePDC"))
        time.sleep(2)
        logger.info(f"Quantidade de PDC selecionada: {get_ini('dados', 'QuantidadePDC')}")

        for i in range(int(get_ini("dados", "QuantidadePDC"))):
            select_element = esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_complemento{i}")
            Select(select_element).select_by_visible_text("PayGo Dedicado Cliente Android")
            time.sleep(2)

            select_element = esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_atributo{i}")
            Select(select_element).select_by_visible_text("PINPad OUTROS - Cliente ou empresa de terceiro")
            time.sleep(1)

        esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_3']").click()
    except (NoSuchElementException, TimeoutException, ElementClickInterceptedException, StaleElementReferenceException) as e:
        logger.warning(f"Falha no cadastro de quantidade de PDC: {e}", exc_info=True)
        sys.exit(1) 

def Windows(navegador, get_ini):
    esperar_e_encontrar(By.XPATH, "//*[@id='produto_div']/div[2]/a").click()
    esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_2']").click()
    logger.info("Pedido Windows iniciado.")
    time.sleep(1)
    
    try:
        select_element = esperar_e_encontrar(By.ID, "passo_3_quantidade_produto")
        Select(select_element).select_by_value(get_ini("dados", "QuantidadePDC"))
        time.sleep(2)
        logger.info(f"Quantidade de PDC selecionada: {get_ini('dados', 'QuantidadePDC')}")

        for i in range(int(get_ini("dados", "QuantidadePDC"))):
            select_element = esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_complemento{i}")
            Select(select_element).select_by_visible_text("Paygo Windows Client")
            time.sleep(2)

            select_element = esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_atributo{i}")
            Select(select_element).select_by_visible_text("PINPad OUTROS - Cliente ou empresa de terceiro")
            time.sleep(1)

        esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_3']").click()

    except (NoSuchElementException, TimeoutException, ElementClickInterceptedException, StaleElementReferenceException) as e:
        logger.warning(f"Falha no cadastro de quantidade de PDC: {e}", exc_info=True)
        sys.exit(1) 

def Smart_Pos(navegador, get_ini):
    esperar_e_encontrar(By.XPATH, "//*[@id='produto_div']/div[3]/a").click()
    esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_2']").click()
    logger.info("Pedido Smart Pos iniciado.")
    time.sleep(1)

    try:
        select_element = esperar_e_encontrar(By.ID, "passo_3_quantidade_produto")
        Select(select_element).select_by_value(get_ini("dados", "QuantidadePDC"))
        time.sleep(2)
        logger.info(f"Quantidade de PDC selecionada: {get_ini('dados', 'QuantidadePDC')}")

        for i in range(int(get_ini("dados", "QuantidadePDC"))):
            select_element = esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_complemento{i}")
            Select(select_element).select_by_visible_text("POS TEF Client Android")
            time.sleep(2)

            select_element = esperar_e_encontrar(By.ID, f"passo_3_grid_sub_produtos_atributo{i}")
            Select(select_element).select_by_visible_text("POS GERTEC GPOS 780")
            time.sleep(1)

        esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_3']").click()

    except (NoSuchElementException, TimeoutException, ElementClickInterceptedException, StaleElementReferenceException) as e:
        logger.warning(f"Falha no cadastro de quantidade de PDC: {e}", exc_info=True)
        sys.exit(1) 
    
logger.info(f"Iniciando processo de cadastro de pedido para o CNPJ: {get_ini('dados', 'CNPJ')}")
esperar_e_encontrar(By.XPATH, "//a[@id='sidebar_main_toggle']").click()
time.sleep(1)
esperar_e_encontrar(By.XPATH, "//a[contains(@href, '/pedido/cadastro')]/ancestor::li[@class='branch']").click()
time.sleep(1)
esperar_e_encontrar(By.XPATH, "//a[contains(@href, '/pedido/cadastro')]").click()
time.sleep(1)
esperar_e_encontrar(By.XPATH, "//*[@id='passo_1_select_politica']").click()
time.sleep(1)

produto = get_ini("dados", "Produto")

if produto in ["DLL", "Control Pay", "Android"]:
    esperar_e_encontrar(By.XPATH, "//*[@id='passo_1_select_politica']/option[3]").click()
    time.sleep(1)
elif produto in ["Windows", "Smart Pos"]:
    esperar_e_encontrar(By.XPATH, "//*[@id='passo_1_select_politica']/option[4]").click()
    time.sleep(1)

esperar_e_encontrar(By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_1']").click()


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


Estabelecimento(navegador, get_ini)
Adquirente(navegador, get_ini)
logger.info("Etapas Estabelecimento e Adquirente finalizadas.")
esperar_e_encontrar(By.XPATH, "//*[@id='form_passo_4']/nav/ul/li[2]/a").click()
time.sleep(3)

alertDialogErros = navegador.find_elements(
    By.XPATH, "//div[@class='col-xs-11 col-sm-4 alert alert-danger animated fadeInDown']"
)

if alertDialogErros:  
    if alertDialogErros[0].is_displayed():  
        logger.error("Adquirente com padrão antigo, favor atualizar no sistema.")
        raise Exception("Adquirente com padrão antigo ou erro no cadastro do estabelecimento, favor atualizar no sistema.")
else:
    logger.info("Adquirente cadastrado com sucesso.")

esperar_e_encontrar(By.XPATH, "//form//button[contains(normalize-space(), 'Gravar e enviar')]").click()
time.sleep(10)

navegador.quit()