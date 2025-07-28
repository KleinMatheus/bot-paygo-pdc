from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import NoSuchElementException
from util import *
from resources import *
import os, time


navegador = conectar_e_logar_Sistema_TEF()

navegador.find_element(By.XPATH, " //div[text()='Cadastros']").click()
time.sleep(3)

navegador.find_element(By.XPATH, " //div[text()='Clientes']").click()
time.sleep(3)

navegador.find_element(By.XPATH, "//input[@name='O1AA']").send_keys(
    get_ini("cadastro_tef", "CNPJ")
)
time.sleep(3)

try:
    lbl_CNPJ = navegador.find_element(
        By.XPATH,
        f"//td//div[text()='{apenas_numeros(get_ini('cadastro_tef', 'CNPJ'))}']"
    )
    if lbl_CNPJ.is_displayed():
        print("Cliente já cadastrado.")
except NoSuchElementException:
    print("CNPJ não encontrado. Realizando cadastro...")

    navegador.find_element(By.XPATH, "//a//span[text()='Novo']").click()
    time.sleep(3)

    navegador.find_element(By.XPATH, "//input[@tabindex=142]").send_keys(
        apenas_numeros(get_ini("cadastro_tef", "CNPJ"))
    )
    time.sleep(2)

    navegador.find_element(By.XPATH, "//input[@tabindex=145]").send_keys(
        get_ini("cadastro_tef", "Fantasia")
    )
    time.sleep(2)

    navegador.find_element(By.XPATH, "//input[@tabindex=154]").send_keys(
        get_ini("cadastro_tef", "NomeCliente")
    )
    time.sleep(2)

    navegador.find_element(By.XPATH, "//input[@tabindex=156]").send_keys(
        get_ini("cadastro_tef", "EmailCliente")
    )
    time.sleep(2)

    if get_ini("cadastro_tef", "CelularCliente").strip():
        navegador.find_element(By.XPATH, "//input[@tabindex=157]").send_keys(
            get_ini("cadastro_tef", "CelularCliente")
        )
    elif get_ini("cadastro_tef", "TelefoneCliente").strip():
        navegador.find_element(By.XPATH, "//input[@tabindex=158]").send_keys(
            get_ini("cadastro_tef", "TelefoneCliente")
        )
    else:
        print("⚠️ Nenhum número de telefone informado.")

    time.sleep(2)

    navegador.find_element(By.XPATH, "//a[@tabindex=140]").click()
    time.sleep(3)

# Cadastro de Adquirentes

navegador.find_element(By.XPATH, "//a//span[text() = 'Afiliações']").click()
time.sleep(3)

adquirentes = get_ini("cadastro_tef", "Adquirente").split(",")

for adquirente in adquirentes:
    adquirente = adquirente.strip()

    navegador.find_element(
        By.XPATH, "//a[@title='Clique para incluir uma nova Aplicação']"
    ).click()
    time.sleep(3)

    campo_adquirente = navegador.find_element(By.XPATH, "//input[@tabindex='143']")
    campo_adquirente.send_keys(adquirente)
    time.sleep(1)
    campo_adquirente.send_keys(Keys.TAB)

    navegador.find_element(By.XPATH, "//input[@tabindex='141']").send_keys(
        get_ini("cadastro_tef", f"{adquirente}_Afiliacao")
    )
    time.sleep(1)
    navegador.find_element(By.XPATH, "//input[@tabindex='142']").send_keys(
        get_ini("cadastro_tef", f"{adquirente}_Logico")
    )
    time.sleep(1)

    navegador.find_element(By.XPATH, "//a[@tabindex=146]").click()
    time.sleep(3)

    navegador.find_element(By.XPATH, "//a[@tabindex=0 and @role='button']//span[text()='Sim']").click()
    time.sleep(3)

navegador.find_element(By.XPATH, "//a[@tabindex=145 and @role='button']").click()
time.sleep(3)

# Cadastro de Aplicações

navegador.find_element(By.XPATH, "//a//span[text() = 'Aplicações Contratadas']").click()
time.sleep(3)

navegador.find_element(By.XPATH, "//a[@tabindex=145]//span[text() = 'Novo']").click()
time.sleep(3)

CNPJ_SH = navegador.find_element(By.XPATH, "//input[@tabindex=139]")
CNPJ_SH.send_keys(get_ini("cadastro_tef", "CNPJ_SH"))
CNPJ_SH.send_keys(Keys.TAB)
time.sleep(3)

aplicacao = navegador.find_element(By.XPATH, "//input[@tabindex=141]")
aplicacao.send_keys(Keys.ARROW_DOWN, Keys.ENTER)
time.sleep(3)

QuantidadePDC = navegador.find_element(By.XPATH, "//input[@tabindex=142]")
QuantidadePDC.clear()
QuantidadePDC.send_keys(get_ini("cadastro_tef", "QuantidadePDC"))
time.sleep(3)

navegador.find_element(By.XPATH, "//input[@tabindex=143]").send_keys(
    get_ini("cadastro_tef", "Id_pedido")
)
time.sleep(3)

navegador.find_element(By.XPATH, "//a[@tabindex=152]").click()
time.sleep(3)


PDCs = get_ini("cadastro_tef", "PDC").split(",")
for pdc in PDCs:
    pdc = pdc.strip()
    PDC=navegador.find_element(By.XPATH, "//div[@role='alertdialog']//input")
    PDC.clear()
    time.sleep(1)
    PDC.send_keys(pdc)
    time.sleep(3)

    navegador.find_element(By.XPATH, "//a[@tabindex=0]//span[text()='OK']").click()
    time.sleep(3)
    
navegador.find_element(By.XPATH, "//a[@tabindex=150]").click()
time.sleep(3)

# Cadastro de PDCs

navegador.find_element(By.XPATH, "//a//span[text() = 'Pedidos PDC']").click()
time.sleep(3)

elemento_pedido = navegador.find_element(
    By.XPATH, f"//td//div[text()='{get_ini('cadastro_tef', 'Id_pedido')}']"
)
ActionChains(navegador).double_click(elemento_pedido).perform()
time.sleep(1)

PDCs_Status = get_ini("cadastro_tef", "PDC").split(",")

for pdc_status in PDCs_Status:
    pdc_status = pdc_status.strip()

    elemento_pdc = navegador.find_element(
        By.XPATH, f"//td//div[text()='{pdc_status}']"
    )
    ActionChains(navegador).double_click(elemento_pdc).perform()
    time.sleep(1)
    
    if get_ini("cadastro_tef", "Produto") == "Control Pay" or get_ini("cadastro_tef", "Produto") == "Windows":
        navegador.find_element(By.XPATH, "//input[@tabindex=140]").send_keys(
            get_ini("cadastro_tef", "Produto")
        )
        navegador.find_element(By.XPATH, "//input[@tabindex=141]").send_keys(
        get_ini("cadastro_tef", f"{pdc_status}_Insalacao")
        )
        time.sleep(3)
        navegador.find_element(By.XPATH, "//input[@tabindex=142]").send_keys(
        get_ini("cadastro_tef", f"{pdc_status}_Senha")
        )
        time.sleep(3)

    campo_status = navegador.find_element(By.XPATH, "//input[@tabindex=145]")
    campo_status.clear()
    time.sleep(1)
    campo_status.send_keys(get_ini("cadastro_tef", "Status_PDC"))
    time.sleep(3)
    campo_status.send_keys(Keys.TAB)
    time.sleep(3)

    navegador.find_element(By.XPATH, "//a[@tabindex=169]").click()
    time.sleep(3)

