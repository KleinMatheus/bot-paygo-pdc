from util import *
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from resources import *
import time

logger = configurar_logger('cancelamento_parcial', 'Bot-Cancelamento-Parcial.log')
navegador = conectar_e_logar()
logger.info("Conectado e logado com sucesso.")

WAIT_TIME = 10
wait = WebDriverWait(navegador, WAIT_TIME)

def esperar_e_encontrar(by, value):
    try:
        el = wait.until(EC.visibility_of_element_located((by, value)))
        time.sleep(1)
        return el
    except Exception as e:
        logger.error(f"Erro ao localizar elemento {value}: {e}", exc_info=True)
        raise

def verificar_ID(navegador):
    elemento_ID = esperar_e_encontrar(By.XPATH, "//*[@id='form_inventario_detalhe']/div[4]/ul/li[3]")
    numero_ID = elemento_ID.text.strip().split(":")[-1].strip()
    logger.info(f"ID do inventário encontrado: {numero_ID}")
    if numero_ID == get_ini("dados", "Id_pedido"):
        logger.info("ID do inventário corresponde ao ID do pedido.")
        print(f"ID do inventário: {numero_ID}")
        return True
    else:
        logger.error(f"ID do inventário ({numero_ID}) não corresponde ao ID do pedido ({get_ini('dados', 'Id_pedido')}), tentando outra vez...")

        Fechar = esperar_e_encontrar(By.XPATH, "//*[@id='modal-pane-n1']/div/div/div[1]/button/span[1]")
        Fechar.click()
        return False

def iniciar_cancelamento_parcial():
    logger.info("Iniciando cancelamento parcial.")
    
    wait.until(EC.element_to_be_clickable((By.XPATH, "//li//button[@class = 'btn btn-default dropdown-toggle']"))).click()
    wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='option_cancelar_comps_button']"))).click()
    time.sleep(2)

    cnpj_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[@id='filter_cnpj_cpf']")))
    cnpj_input.send_keys(get_ini("dados", "CNPJ"))
    time.sleep(1.5)
    cnpj_input.send_keys(Keys.DOWN, Keys.ENTER)
    
    produto = wait.until(EC.element_to_be_clickable((By.ID, "ID_Produto")))
    produto.click()
    time.sleep(2)
    select = Select(produto)
    select.select_by_visible_text(get_ini('dados', 'Produto_Parcial'))
    time.sleep(2)

    wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='tipoCancelamento']"))).click()
    wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='tipoCancelamento']/option[2]"))).click()
    wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@name='button-avancar' and @rel='#form_cancelamento']"))).click()
    time.sleep(2)
    
    
    for pdc in get_ini("dados", "PDC").split(","):
        try:
            checkbox = wait.until(EC.element_to_be_clickable((By.XPATH, f"//td[text()='{pdc.strip()}']/ancestor::tr//input[@type='checkbox']")))
            checkbox.click()
            logger.info(f"PDC {pdc.strip()} selecionado.")
            time.sleep(1)
        except NoSuchElementException:
            logger.error(f"PDC {pdc.strip()} não encontrado na lista de inventário.")
            continue
    
    wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_2']"))).click()
    time.sleep(1.5)
    
    motivo = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='ID_MotivoCancelamento']")))
    motivo.click()
    time.sleep(1.5)
    
    opcao = wait.until(EC.element_to_be_clickable((By.XPATH, f"//select[@id='ID_MotivoCancelamento']/option[text()='{get_ini('dados', 'MotivoCancelamento')}']")))
    opcao.click()
    time.sleep(1.5)
    
    data_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[@id='DataCancelamentoAgendamento']")))
    data_input.click()
    navegador.execute_script("arguments[0].value = '';", data_input)
    data_input.send_keys(get_ini("dados", "DataCancelamento"))
    data_input.send_keys(Keys.ENTER)
    logger.info(f"Data de cancelamento definida: {get_ini('dados', 'DataCancelamento')}")
    
    wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='confirmar_solicitacao']"))).click()
    logger.info("Cancelamento concluído com sucesso!")
    
logger.info("Iniciando navegação até tela de inventário.")
esperar_e_encontrar(By.XPATH, "//a[@id='sidebar_main_toggle']").click()
esperar_e_encontrar(By.XPATH, "//ul[@id='treeview']//li[text()='Inventário']").click()
esperar_e_encontrar(By.XPATH, "//ul[@id='treeview']//li[text()='Consulta']").click()
esperar_e_encontrar(By.XPATH, "//a[contains(@href, 'inventario/consulta/personalizada-niveis')]").click()

consulta = esperar_e_encontrar(By.XPATH, "//*[@id='filter_cnpj_cpf']")
consulta.send_keys(get_ini("dados", "CNPJ"))
time.sleep(2)
consulta.send_keys(Keys.DOWN, Keys.ENTER)
time.sleep(2)

try:
    WebDriverWait(navegador, 10).until(EC.element_to_be_clickable((By.XPATH, "//*[@id='modal-pane-n1-body']")))
    logger.info(f"ID {get_ini('dados', 'Id_pedido')} encontrado diretamente no popup.")
    if verificar_ID(navegador):
        iniciar_cancelamento_parcial()

except TimeoutException:
    logger.info("Nenhum inventário aprovado direto no popup. Verificando lista.")
    botoes = navegador.find_elements(By.XPATH, "//button[@cmd='detail']")
    total_botoes = len(botoes)
    logger.info(f"{total_botoes} registros encontrados na lista de inventário.")

    for i in range(1, total_botoes + 1):
        try:
            botao = wait.until(EC.element_to_be_clickable((By.XPATH, f"(//button[@cmd='detail'])[{i}]")))
            botao.click()
            if verificar_ID(navegador):
                iniciar_cancelamento_parcial()
                break  
        except (TimeoutException, NoSuchElementException) as e:
            logger.warning(f"Não foi possível clicar no botão de índice {i}: {e}")
            continue
        
        
        
