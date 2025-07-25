from util import conectar_e_logar
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from resources import *
from util import *

import time


navegador = conectar_e_logar()


def Cancelado(navegador):
    Fechar = navegador.find_element(
        By.XPATH, "//*[@id='modal-pane-n1']/div/div/div[1]/button/span[1]"
    )
    Fechar.click()
    time.sleep(3)


def Aprovado(navegador):
    BTNoperacao = navegador.find_element(
        By.XPATH,
        "//button[contains(@class, 'dropdown-toggle') and @data-toggle='dropdown']",
    )
    BTNoperacao.click()
    time.sleep(3)

    CancelarComplemento = navegador.find_element(
        By.XPATH, "//*[@id='option_cancelar_comps_button']"
    )
    CancelarComplemento.click()
    time.sleep(3)

    CNPJCancelamento = navegador.find_element(By.XPATH, "//*[@id='filter_cnpj_cpf']")
    CNPJCancelamento.send_keys(get_ini("dados", "CNPJ"))
    time.sleep(3)

    CNPJCancelamento.send_keys(Keys.ARROW_DOWN, Keys.ENTER)
    time.sleep(3)

    produto = navegador.find_element(By.XPATH, "//*[@id='ID_Produto']")
    produto.click()
    time.sleep(3)

    produto.send_keys(Keys.ARROW_DOWN, Keys.ENTER)
    time.sleep(3)

    TipoCancelamento = navegador.find_element(By.XPATH, "//*[@id='tipoCancelamento']")
    TipoCancelamento.click()
    time.sleep(3)

    navegador.find_element(By.XPATH, "//*[@id='tipoCancelamento']/option[2]").click()
    time.sleep(3)

    Proceguir = navegador.find_element(
        By.XPATH, "//a[@name='button-avancar' and @rel='#form_cancelamento']"
    )
    Proceguir.click()
    time.sleep(3)

    ClickTodos = navegador.find_element(By.XPATH, "//*[@id='chkTodos']")
    ClickTodos.click()
    time.sleep(3)

    Proceguir2 = navegador.find_element(
        By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_2']"
    )
    Proceguir2.click()
    time.sleep(3)

    MotivoCancelamento = navegador.find_element(
        By.XPATH, "//*[@id='ID_MotivoCancelamento']"
    )
    MotivoCancelamento.click()
    time.sleep(3)

    OpcaoMotivo = navegador.find_element(
        By.XPATH, f"//select[@id='ID_MotivoCancelamento']/option[text()='{get_ini('dados', 'MotivoCancelamento')}']"
    )
    OpcaoMotivo.click()
    time.sleep(3)

    DataCancelamento = navegador.find_element(
        By.XPATH, "//*[@id='DataCancelamentoAgendamento']"
    )
    DataCancelamento.click()
    navegador.execute_script("arguments[0].value = '';", DataCancelamento)
    DataCancelamento.send_keys(get_ini("dados", "DataCancelamento"))
    DataCancelamento.send_keys(Keys.ENTER)
    time.sleep(3)

    botaoConcluir = navegador.find_element(By.XPATH, "//*[@id='confirmar_solicitacao']")
    botaoConcluir.click()
    time.sleep(3)

    print("Cancelamento concluído com sucesso!")


time.sleep(3)

navegador.find_element(By.XPATH, "//a[@id='sidebar_main_toggle']").click()
time.sleep(2)

navegador.find_element(
    By.XPATH, "//ul[@id='treeview']//li[text()='Inventário']"
).click()
navegador.find_element(By.XPATH, "//ul[@id='treeview']//li[text()='Consulta']").click()
navegador.find_element(
    By.XPATH, "//a[contains(@href, 'inventario/consulta/personalizada-niveis')]"
).click()

time.sleep(1.5)

ConsultaCnpj = navegador.find_element(By.XPATH, "//*[@id='filter_cnpj_cpf']")
ConsultaCnpj.send_keys(get_ini("dados", "CNPJ"))
time.sleep(1)
ConsultaCnpj.send_keys(Keys.ARROW_DOWN, Keys.ENTER)
time.sleep(3)


try:
    modal = navegador.find_element(By.XPATH, "//*[@id='modal-pane-n1-body']")
    if modal.is_displayed():
        time.sleep(3)
        Aprovado(navegador)
        navegador.quit()
        exit()
except NoSuchElementException:
    pass


index = 1

while True:
    try:
        botao = navegador.find_element(By.XPATH, f"(//button[@cmd='detail'])[{index}]")
        botao.click()
        time.sleep(5)

        elemento_status = navegador.find_element(
            By.XPATH,
            "//li[contains(@class, 'list-group-item') and contains(., 'Status do inventário')]",
        )
        texto = elemento_status.text.strip()
        status = texto.split(":")[-1].replace('"', "").strip().lower()

        if status == "cancelado":
            Cancelado(navegador)
            index += 1
            time.sleep(3)
        elif status in ["aprovado", "instalado", "aguardando instalação"]:
            Aprovado(navegador)
            break
        else:
            print(f"Status desconhecido: {status}, pulando...")
            Cancelado(navegador)
            index += 1
            time.sleep(3)

    except NoSuchElementException:
        break

time.sleep(5)
navegador.quit()
