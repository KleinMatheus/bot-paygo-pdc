from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import NoSuchElementException, ElementNotInteractableException, TimeoutException
from util import *
from resources import *
import time, sys

logger = configurar_logger(
    nome_logger="cadastro_tef", nome_arquivo="Bot-Cadastro-TEF.log"
)

def cadastrar_pdc_aplicacao():
    navegador.find_element(By.XPATH, "//div[@role='alertdialog']//span[text()='OK']").click()
    time.sleep(1)
    

    navegador.find_element(By.XPATH, "//a[@tabindex='151']//span[normalize-space()='Cancelar']").click()
    time.sleep(1)
    
    navegador.find_element(By.XPATH, "//a[@tabindex='150']").click()
    time.sleep(1)
    
    navegador.find_element(By.XPATH, "//a//span[text() = 'Pedidos PDC']").click()
    time.sleep(3)
    logger.info("Iniciando cadastro do ID e PDC na aplicação.")
    
    navegador.find_element(By.XPATH, "//a[@tabindex='155']").click()
    time.sleep(1)
    
    QuantidadePDC = navegador.find_element(By.XPATH, "//input[@tabindex=159]")
    QuantidadePDC.clear()
    QuantidadePDC.send_keys(get_ini("cadastro_tef", "QuantidadePDC"))
    time.sleep(3)
    
    navegador.find_element(By.XPATH, "//input[@tabindex=160]").send_keys(get_ini("cadastro_tef", "Id_pedido"))
    time.sleep(3)
    
    aplicacao = navegador.find_element(By.XPATH, "//input[@tabindex=162]")
    aplicacao.send_keys(Keys.ARROW_DOWN, Keys.ENTER)
    time.sleep(3)
    
    campo_status = navegador.find_element(By.XPATH, "//input[@tabindex=163]")
    campo_status.clear()
    time.sleep(1)
    campo_status.send_keys(get_ini("cadastro_tef", "Status_PDC"))
    time.sleep(1.5)
    campo_status.send_keys(Keys.TAB)
    time.sleep(1.5)

    navegador.find_element(By.XPATH, "//a[@tabindex='169']//span[normalize-space()='Salvar']").click()
    time.sleep(1)

    elemento_pedido = navegador.find_element(By.XPATH, f"//td//div[text()='{get_ini('cadastro_tef', 'Id_pedido')}']")
    ActionChains(navegador).double_click(elemento_pedido).perform()
    time.sleep(1)

    cadastro_pdc = navegador.find_element(By.XPATH, "//td//div[normalize-space(text())='']")
    ActionChains(navegador).double_click(cadastro_pdc).perform()
    time.sleep(1)
    
    lista_pdc = get_ini("cadastro_tef", "PDC").split(",")

    for pdc_atual in lista_pdc:
        pdc_atual = pdc_atual.strip() 


        campo_pdc = navegador.find_element(By.XPATH, "//input[@tabindex=140]")
        campo_pdc.clear()
        campo_pdc.send_keys(pdc_atual)

        if get_ini("cadastro_tef", "Produto") in ["Control Pay", "Windows"]:
            
            instalacao = get_ini("cadastro_tef", f"{pdc_atual}_Insalacao")
            navegador.find_element(By.XPATH, "//input[@tabindex=141]").send_keys(instalacao)
            logger.info(f"Instalação do PDC {pdc_atual} cadastrada com sucesso.")

            senha = get_ini("cadastro_tef", f"{pdc_atual}_Senha")
            navegador.find_element(By.XPATH, "//input[@tabindex=142]").send_keys(senha)
            logger.info(f"Senha do PDC {pdc_atual} cadastrada com sucesso.")

        navegador.find_element(By.XPATH, "//a[@tabindex=169]").click()
        time.sleep(2)
        logger.info(f"PDC {pdc_atual} salvo com sucesso.")




try:
    navegador = conectar_e_logar_Sistema_TEF()
    logger.info("Iniciando cadastro no Sistema TEF...")
except Exception as e:
    logger.critical("Falha ao conectar ou logar no Sistema TEF.", exc_info=True)
    sys.exit(1)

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
        f"//td//div[text()='{apenas_numeros(get_ini('cadastro_tef', 'CNPJ'))}']",
    )
    if lbl_CNPJ.is_displayed():
        print("Cliente já cadastrado.")
        logger.info("Cliente já cadastrado no Sistema TEF.")
except NoSuchElementException:
    print("CNPJ não encontrado. Realizando cadastro...")
    logger.info(
        f"CNPJ {apenas_numeros(get_ini('cadastro_tef', 'CNPJ'))} não encontrado. Iniciando cadastro de novo cliente."
    )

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

    salvar = navegador.find_element(By.XPATH, "//a[@tabindex=140]").click()
    time.sleep(3)

    try:
        Alerta = navegador.find_element(By.XPATH, "//div[@role='alertdialog']")
        if Alerta.is_displayed():
            logger.critical("Erro ao realizar cadastro no Sistema TEF.", exc_info=True)
            sys.exit(1)
    except NoSuchElementException:
        logger.info("Cadastro realizado com sucesso no Sistema TEF.")

# Cadastro de Adquirentes

navegador.find_element(By.XPATH, "//a//span[text() = 'Afiliações']").click()
time.sleep(3)

try:
    verificar_adquirente = navegador.find_element(
        By.XPATH, f"//td[div[text()='{get_ini('cadastro_tef', 'Adquirente')}']]"
    )
    if verificar_adquirente.is_displayed():
        print("Adquirente já cadastrado.")
        logger.info("Adquirente já cadastrado no Sistema TEF.")
        navegador.find_element(
            By.XPATH, "//a[@tabindex=145 and @role='button']"
        ).click()
        time.sleep(3)

except NoSuchElementException:
    print("Adquirente não encontrado. Realizando cadastro...")
    logger.info(
        f"Adquirente {get_ini('cadastro_tef', 'Adquirente')} não encontrado. Iniciando cadastro de novo adquirente."
    )

    adquirentes = get_ini("cadastro_tef", "Adquirente").split(",")

    for adquirente in adquirentes:
        nome_exibido = adquirente.strip()
        nome_ini = nome_exibido.lower().replace(" ", "_")

        navegador.find_element(
            By.XPATH, "//a[@title='Clique para incluir uma nova Aplicação']"
        ).click()
        time.sleep(3)

        campo_adquirente = navegador.find_element(By.XPATH, "//input[@tabindex='143']")
        campo_adquirente.send_keys(nome_exibido)
        time.sleep(1)
        campo_adquirente.send_keys(Keys.TAB)

        afiliacao = get_ini("cadastro_tef", f"{nome_ini}_afiliacao")
        logico = get_ini("cadastro_tef", f"{nome_ini}_logico")
        navegador.find_element(By.XPATH, "//input[@tabindex='141']").send_keys(
            afiliacao
        )
        time.sleep(1)
        navegador.find_element(By.XPATH, "//input[@tabindex='142']").send_keys(logico)
        time.sleep(1)

        navegador.find_element(By.XPATH, "//a[@tabindex=146]").click()
        time.sleep(3)

        navegador.find_element(
            By.XPATH, "//a[@tabindex=0 and @role='button']//span[text()='Sim']"
        ).click()
        time.sleep(3)

        logger.info(f"Adquirente {nome_exibido} cadastrado com sucesso no Sistema TEF.")

    navegador.find_element(By.XPATH, "//a[@tabindex=145 and @role='button']").click()
    time.sleep(3)


# Cadastro de Aplicações

navegador.find_element(By.XPATH, "//a//span[text() = 'Aplicações Contratadas']").click()
time.sleep(3)

navegador.find_element(By.XPATH, "//a[@tabindex=145]//span[text() = 'Novo']").click()
time.sleep(3)

try:
    CNPJ_SH = navegador.find_element(By.XPATH, "//input[@tabindex=139]")
    CNPJ_SH.send_keys(get_ini("cadastro_tef", "CNPJ_SH"))
    CNPJ_SH.send_keys(Keys.TAB)
    time.sleep(3)
    aplicacao = navegador.find_element(By.XPATH, "//input[@tabindex=141]")
    aplicacao.send_keys(Keys.ARROW_DOWN, Keys.ENTER)
    time.sleep(3)
except (NoSuchElementException, ElementNotInteractableException, TimeoutException) as e:
    logger.warning("Erro ao cadastrar o número da aplicação.", exc_info=True)
    raise Exception("Erro ao cadastrar o número da aplicação") from e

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
try:
    alerta = navegador.find_element(By.XPATH, "//div[@role='alertdialog']//div[text()='Aplicação já cadastrada']")
    if alerta.is_displayed():
        logger.warning("Aplicação já cadastrada no Sistema TEF.")
        cadastrar_pdc_aplicacao()
except NoSuchElementException:
    logger.info("Cadastro de aplicação realizado com sucesso.")


PDCs = get_ini("cadastro_tef", "PDC").split(",")
for pdc in PDCs:
    pdc = pdc.strip()
    PDC = navegador.find_element(By.XPATH, "//div[@role='alertdialog']//input")
    PDC.clear()
    time.sleep(1)
    PDC.send_keys(pdc)
    time.sleep(3)

    navegador.find_element(By.XPATH, "//a[@tabindex=0]//span[text()='OK']").click()
    time.sleep(3)
    logger.info(f"PDC {pdc} cadastrado com sucesso no Sistema TEF.")

navegador.find_element(By.XPATH, "//a[@tabindex=150]").click()
time.sleep(3)

# Cadastro de PDCs

navegador.find_element(By.XPATH, "//a//span[text() = 'Pedidos PDC']").click()
time.sleep(3)

logger.info("Iniciando cadastro de status dos PDCs no Sistema TEF.")

elemento_pedido = navegador.find_element(
    By.XPATH, f"//td//div[text()='{get_ini('cadastro_tef', 'Id_pedido')}']"
)
ActionChains(navegador).double_click(elemento_pedido).perform()
time.sleep(1.5)

PDCs_Status = get_ini("cadastro_tef", "PDC").split(",")

for pdc_status in PDCs_Status:
    pdc_status = pdc_status.strip()

    elemento_pdc = navegador.find_element(By.XPATH, f"//td//div[text()='{pdc_status}']")
    ActionChains(navegador).double_click(elemento_pdc).perform()
    time.sleep(1.5)

    if (
        get_ini("cadastro_tef", "Produto") == "Control Pay"
        or get_ini("cadastro_tef", "Produto") == "Windows"
    ):
        navegador.find_element(By.XPATH, "//input[@tabindex=141]").send_keys(
            get_ini("cadastro_tef", f"{pdc_status}_Insalacao")
        )
        time.sleep(3)

        logger.info(f"Instalação do PDC {pdc_status} cadastrada com sucesso.")

        navegador.find_element(By.XPATH, "//input[@tabindex=142]").send_keys(
            get_ini("cadastro_tef", f"{pdc_status}_Senha")
        )
        time.sleep(3)
        logger.info(f"Senha do PDC {pdc_status} cadastrada com sucesso.")

    campo_status = navegador.find_element(By.XPATH, "//input[@tabindex=145]")
    campo_status.clear()
    time.sleep(1)
    campo_status.send_keys(get_ini("cadastro_tef", "Status_PDC"))
    time.sleep(3)
    campo_status.send_keys(Keys.TAB)
    time.sleep(3)
    logger.info(
        f"Status do PDC {pdc_status} atualizado para {get_ini('cadastro_tef', 'Status_PDC')} com sucesso."
    )

    navegador.find_element(By.XPATH, "//a[@tabindex=169]").click()
    time.sleep(3)

navegador.quit()
logger.info("Cadastro do pedido concluído com sucesso.")
