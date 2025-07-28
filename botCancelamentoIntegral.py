from util import conectar_e_logar
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from resources import *
from util import *
import time

navegador = conectar_e_logar()
WAIT_TIME = 10
wait = WebDriverWait(navegador, WAIT_TIME)

def Cancelado(navegador):
    Fechar = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='modal-pane-n1']/div/div/div[1]/button/span[1]")))
    Fechar.click()

def Aprovado(navegador):
    BTNoperacao = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'dropdown-toggle') and @data-toggle='dropdown']")))
    BTNoperacao.click()

    CancelarComplemento = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='option_cancelar_comps_button']")))
    CancelarComplemento.click()

    CNPJCancelamento = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[@id='filter_cnpj_cpf']")))
    CNPJCancelamento.send_keys(get_ini("dados", "CNPJ"))
    time.sleep(1)
    CNPJCancelamento.send_keys(Keys.ARROW_DOWN, Keys.ENTER)

    produto = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='ID_Produto']")))
    produto.click()
    time.sleep(1)
    produto.send_keys(Keys.ARROW_DOWN, Keys.ENTER)

    TipoCancelamento = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='tipoCancelamento']")))
    TipoCancelamento.click()

    wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='tipoCancelamento']/option[2]"))).click()

    Proceguir = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@name='button-avancar' and @rel='#form_cancelamento']")))
    Proceguir.click()
    time.sleep(1)

    ClickTodos = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='chkTodos']")))
    ClickTodos.click()

    Proceguir2 = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_2']")))
    Proceguir2.click()

    MotivoCancelamento = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='ID_MotivoCancelamento']")))
    MotivoCancelamento.click()

    OpcaoMotivo = wait.until(EC.element_to_be_clickable((By.XPATH, f"//select[@id='ID_MotivoCancelamento']/option[text()='{get_ini('dados', 'MotivoCancelamento')}']")))
    OpcaoMotivo.click()

    DataCancelamento = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[@id='DataCancelamentoAgendamento']")))
    DataCancelamento.click()
    navegador.execute_script("arguments[0].value = '';", DataCancelamento)
    DataCancelamento.send_keys(get_ini("dados", "DataCancelamento"))
    DataCancelamento.send_keys(Keys.ENTER)

    botaoConcluir = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='confirmar_solicitacao']")))
    botaoConcluir.click()

    print("Cancelamento concluído com sucesso!")

try:
    wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@id='sidebar_main_toggle']"))).click()

    wait.until(EC.element_to_be_clickable((By.XPATH, "//ul[@id='treeview']//li[text()='Inventário']"))).click()
    wait.until(EC.element_to_be_clickable((By.XPATH, "//ul[@id='treeview']//li[text()='Consulta']"))).click()
    wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(@href, 'inventario/consulta/personalizada-niveis')]"))).click()

    ConsultaCnpj = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[@id='filter_cnpj_cpf']")))
    ConsultaCnpj.send_keys(get_ini("dados", "CNPJ"))
    time.sleep(1)
    ConsultaCnpj.send_keys(Keys.ARROW_DOWN, Keys.ENTER)
    time.sleep(2)

    try:
        WebDriverWait(navegador, 3).until(EC.visibility_of_element_located((By.XPATH, "//*[@id='modal-pane-n1-body']")))
        Aprovado(navegador)
        navegador.quit()
        exit()
    except TimeoutException:
        pass

    index = 1
    while True:
        try:
            botao = wait.until(EC.element_to_be_clickable((By.XPATH, f"(//button[@cmd='detail'])[{index}]")))
            botao.click()

            elemento_status = wait.until(EC.visibility_of_element_located((By.XPATH, "//li[contains(@class, 'list-group-item') and contains(., 'Status do inventário')]")))
            texto = elemento_status.text.strip()
            status = texto.split(":")[-1].replace('"', "").strip().lower()

            if status == "cancelado":
                Cancelado(navegador)
                index += 1
            elif status in ["aprovado", "instalado", "aguardando instalação"]:
                Aprovado(navegador)
                break
            else:
                print(f"Status desconhecido: {status}, pulando...")
                Cancelado(navegador)
                index += 1

        except TimeoutException:
            print("Não foram encontrados mais itens na lista.")
            break
        except NoSuchElementException:
            print("Busca finalizada (NoSuchElementException).")
            break

finally:
    navegador.quit()
