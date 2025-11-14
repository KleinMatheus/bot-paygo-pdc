from util import *
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from resources import *
import time
import sys

logger = configurar_logger('cancelamento_integral', 'Bot-Cancelamento-Integral.log')
navegador = conectar_e_logar()
logger.info("Conectado e logado com sucesso.")

WAIT_TIME = 10
wait = WebDriverWait(navegador, WAIT_TIME)

def Cancelado(navegador):
    try:
        Fechar = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='modal-pane-n1']/div/div/div[1]/button/span[1]")))
        Fechar.click()
        logger.info("Pedido cancelado, tentando outra vez...")
    except Exception as e:
        logger.error("Erro ao cancelar item atual.", exc_info=True)

def Aprovado(navegador):
    try:
        logger.info(f"Iniciando processo de cancelamento integral do CNPJ {get_ini('dados', 'CNPJ')}")

        wait.until(EC.element_to_be_clickable((By.XPATH, "//li//button[@class = 'btn btn-default dropdown-toggle']"))).click()
        wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='option_cancelar_comps_button']"))).click()

        cnpj_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[@id='filter_cnpj_cpf']")))
        cnpj_input.send_keys(get_ini("dados", "CNPJ"))
        time.sleep(2)
        cnpj_input.send_keys(Keys.ARROW_DOWN, Keys.ENTER)
        time.sleep(2)

        produto = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='ID_Produto']")))
        produto.click()
        time.sleep(2)
        produto.send_keys(Keys.ARROW_DOWN, Keys.ENTER)
        time.sleep(2)


        wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='tipoCancelamento']"))).click()
        wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='tipoCancelamento']/option[2]"))).click()
        time.sleep(2)


        wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@name='button-avancar' and @rel='#form_cancelamento']"))).click()
        time.sleep(2)

        wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='chkTodos']"))).click()
        wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_2']"))).click()

        motivo = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='ID_MotivoCancelamento']")))
        motivo.click()

        opcao = wait.until(EC.element_to_be_clickable((By.XPATH, f"//select[@id='ID_MotivoCancelamento']/option[text()='{get_ini('dados', 'MotivoCancelamento')}']")))
        opcao.click()

        data_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[@id='DataCancelamentoAgendamento']")))
        data_input.click()
        navegador.execute_script("arguments[0].value = '';", data_input)
        data_input.send_keys(get_ini("dados", "DataCancelamento"))
        data_input.send_keys(Keys.ENTER)
        logger.info(f"Data de cancelamento definida: {get_ini('dados', 'DataCancelamento')}")

        wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='confirmar_solicitacao']"))).click()
        logger.info("Cancelamento concluído com sucesso!")
        time.sleep(2)

    except Exception as e:
        logger.error("Erro durante o processo de cancelamento.", exc_info=True)
        raise

try:
    logger.info("Iniciando navegação até tela de inventário.")
    wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@id='sidebar_main_toggle']"))).click()
    time.sleep(1)
    wait.until(EC.element_to_be_clickable((By.XPATH, "//ul[@id='treeview']//li[text()='Inventário']"))).click()
    time.sleep(1)
    wait.until(EC.element_to_be_clickable((By.XPATH, "//ul[@id='treeview']//li[text()='Consulta']"))).click()
    time.sleep(1)
    wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(@href, 'inventario/consulta/personalizada-niveis')]"))).click()
    time.sleep(1)

    consulta = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[@id='filter_cnpj_cpf']")))
    consulta.send_keys(get_ini("dados", "CNPJ"))
    time.sleep(2)
    consulta.send_keys(Keys.ARROW_DOWN, Keys.ENTER)
    time.sleep(2)

    try:
        WebDriverWait(navegador, 3).until(EC.visibility_of_element_located((By.XPATH, "//*[@id='modal-pane-n1-body']")))
        time.sleep(1)
        Aprovado(navegador)
    except TimeoutException:
        logger.info("Nenhum inventário aprovado direto no popup. Verificando lista.")

    index = 1
    while True:
        try:
            botao = wait.until(EC.element_to_be_clickable((By.XPATH, f"(//button[@cmd='detail'])[{index}]")))
            botao.click()

            elemento_status = wait.until(EC.visibility_of_element_located((By.XPATH, "//li[contains(@class, 'list-group-item') and contains(., 'Status do inventário')]")))
            texto = elemento_status.text.strip()
            status = texto.split(":")[-1].replace('"', "").strip().lower()
            logger.info(f"Status do inventário encontrado: {status}")

            if status == "cancelado":
                Cancelado(navegador)
                index += 1
            elif status in ["aprovado", "instalado", "aguardando instalação"]:
                Aprovado(navegador)
                break
            else:
                logger.warning(f"Status desconhecido: {status}. Pulando...")
                Cancelado(navegador)
                index += 1

        except TimeoutException:
            logger.info("Não foram encontrados mais itens na lista.")
            break
        except NoSuchElementException:
            logger.info("Busca finalizada (NoSuchElementException).")
            break

except Exception as e:
    logger.error("Erro inesperado no fluxo principal.", exc_info=True)
    sys.exit(1)

finally:
    navegador.quit()
    logger.info("Navegador encerrado.")
