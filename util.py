from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import re
from dotenv import load_dotenv
import os, time, logging


def conectar_e_logar():
    load_dotenv()
    login = os.environ.get("LOGIN")
    senha = os.environ.get("SENHA")

    if login is None or senha is None:
        raise ValueError("LOGIN e SENHA não estão definidos no .env")

    navegador = webdriver.Chrome()
    navegador.get("https://web.ntkonline.com.br/usuario/login")
    navegador.maximize_window()

    navegador.find_element("id", "login").send_keys(login)
    navegador.find_element("id", "senha").send_keys(senha)

    acessar = navegador.find_element(By.XPATH, "//form[@id='formulario_login']//button")
    acessar.click()
    time.sleep(3)

    return navegador


def conectar_e_logar_Sistema_TEF():
    load_dotenv()
    login = os.environ.get("LOGINSistemaTEF")
    senha = os.environ.get("SENHASistemaTEF")

    if login is None or senha is None:
        raise ValueError("LOGIN e SENHA não estão definidos no .env")

    navegador = webdriver.Chrome()
    navegador.get("http://projetoacbr.jelastic.saveincloud.net:9005/")
    time.sleep(2)
    navegador.maximize_window()
    time.sleep(1)

    navegador.find_element(By.XPATH, "//input[@placeholder='Usuário']").send_keys(login)
    navegador.find_element(By.XPATH, "//input[@placeholder='Senha']").send_keys(senha)
    time.sleep(1)

    navegador.find_element(By.XPATH, "//*[@id='O76_id-btnEl']").click()
    time.sleep(3)

    return navegador


def Estabelecimento(navegador, get_ini):
    campo = navegador.find_element(By.XPATH, "//*[@id='passo_4_CNPJ']")
    campo.click()
    campo.send_keys(get_ini("dados", "CNPJ"))
    time.sleep(3)

    navegador.find_element(By.XPATH, "//*[@id='cnpj_carregar_button']").click()
    time.sleep(8)

    Razao = navegador.find_element(By.XPATH, "//*[@id='passo_4_razao_social']")
    Apelido = navegador.find_element(By.XPATH, "//*[@id='passo_4_apelido']")

    valor_razao = Razao.get_attribute("value")
    Apelido.clear()
    Apelido.send_keys(valor_razao)
    time.sleep(3)

    verificar = navegador.find_element(By.XPATH, "//*[@id='passo_4_endereco_entrega_contato']")
    if verificar.text.strip() == "":
        navegador.find_element(
            By.XPATH, "//*[@id='passo_4_adicionar_instalacao_contato_button']"
        ).click()
        time.sleep(3)

        navegador.find_element(By.XPATH, "//*[@id='contato_nome']").send_keys(
            get_ini("dados", "NomeCliente")
        )
        time.sleep(3)

        navegador.find_element(By.XPATH, "//*[@id='contato_email']").send_keys(
            get_ini("dados", "EmailCliente")
        )
        time.sleep(3)

        navegador.find_element(By.XPATH, "//*[@id='contato_ddd']").send_keys(
            get_ini("dados", "DDDCliente")
        )
        time.sleep(3)

        navegador.find_element(By.XPATH, "//*[@id='contato_telefone']").send_keys(
            get_ini("dados", "TelefoneCliente")
        )
        time.sleep(3)

        navegador.find_element(
            By.XPATH, "//*[@id='formulario_cadastro_contato']/div/div/div[7]/div/div/button"
        ).click()
        time.sleep(5)

        navegador.find_element(
            By.XPATH, "//*[@id='modal-pane-n1']/div/div/div[3]/button"
        ).click()
        time.sleep(3)
 

def Adquirente(navegador, get_ini):
    adquirentes = get_ini("dados", "Adquirente").split(
        ","
    )  # Suporte a múltiplas adquirentes
    for adquirente in adquirentes:
        adquirente = adquirente.strip()

        match adquirente:
            case "Rede":
                navegador.find_element(
                    By.XPATH,
                    "//img[contains(@src, 'rede_color.png') and contains(@class, 'image_adquirentes_opacity')]",
                ).click()
                time.sleep(3)

                linha = navegador.find_element(
                    By.XPATH, "//tr[@role='row' and contains(., 'REDE')]"
                )
                inputs = linha.find_elements(By.XPATH, ".//input")
                inputs[0].send_keys(get_ini("dados", f"{adquirente}_Logico"))
                time.sleep(3)

            case "Stone":
                navegador.find_element(
                    By.XPATH,
                    "//img[contains(@src, 'stone_color.png') and contains(@class, 'image_adquirentes_opacity')]",
                ).click()
                time.sleep(3)

                linha = navegador.find_element(
                    By.XPATH, "//tr[@role='row' and contains(., 'STONE')]"
                )
                inputs = linha.find_elements(By.XPATH, ".//input")
                inputs[0].send_keys(get_ini("dados", f"{adquirente}_Afiliacao"))
                inputs[1].send_keys(get_ini("dados", f"{adquirente}_Logico"))
                time.sleep(3)

            case "Cielo":
                navegador.find_element(
                    By.XPATH,
                    "//img[contains(@src, 'cielo_color.png') and contains(@class, 'image_adquirentes_opacity')]",
                ).click()
                time.sleep(3)

                linha = navegador.find_element(
                    By.XPATH, "//tr[@role='row' and contains(., 'CIELO')]"
                )
                inputs = linha.find_elements(By.XPATH, ".//input")
                inputs[0].send_keys(get_ini("dados", f"{adquirente}_Afiliacao"))
                inputs[1].send_keys(get_ini("dados", f"{adquirente}_Logico"))
                time.sleep(3)

            case "Getnet":
                navegador.find_element(
                    By.XPATH,
                    "//img[contains(@src, 'getnet_color.png') and contains(@class, 'image_adquirentes_opacity')]",
                ).click()
                time.sleep(3)

                linha = navegador.find_element(
                    By.XPATH, "//tr[@role='row' and contains(., 'GETNET')]"
                )
                inputs = linha.find_elements(By.XPATH, ".//input")
                inputs[0].send_keys(get_ini("dados", f"{adquirente}_Afiliacao"))
                inputs[1].send_keys(get_ini("dados", f"{adquirente}_Logico"))
                time.sleep(3)

            case "Bin":
                navegador.find_element(
                    By.XPATH,
                    "//img[contains(@src, 'bin.png') and contains(@class, 'image_adquirentes_opacity')]",
                ).click()
                time.sleep(3)

                linha = navegador.find_element(
                    By.XPATH, "//tr[@role='row' and contains(., 'BIN')]"
                )
                inputs = linha.find_elements(By.XPATH, ".//input")
                inputs[0].send_keys(get_ini("dados", f"{adquirente}_Afiliacao"))
                inputs[1].send_keys(get_ini("dados", f"{adquirente}_Logico"))
                time.sleep(3)

            case "Pix C6Bank":
                navegador.find_element(
                    By.XPATH,
                    "//img[contains(@src, 'pix-c6bank.png') and contains(@class, 'image_adquirentes_opacity')]",
                ).click()
                time.sleep(3)

            case "PagSeguro":
                navegador.find_element(
                    By.XPATH, "//*[@id='btn_outras_afiliacoes']"
                ).click()
                time.sleep(3)

                navegador.find_element(
                    By.XPATH,
                    "//img[contains(@src, 'logo_pagseguro.png') and contains(@class, 'image_adquirentes_opacity')]",
                ).click()
                time.sleep(3)

                linha = navegador.find_element(
                    By.XPATH, "//tr[@role='row' and contains(., 'PagSeguro')]"
                )
                inputs = linha.find_elements(By.XPATH, ".//input")
                inputs[0].send_keys(get_ini("dados", f"{adquirente}_Logico"))
                time.sleep(3)

            case "SafraPay":
                navegador.find_element(
                    By.XPATH, "//*[@id='btn_outras_afiliacoes']"
                ).click()
                time.sleep(3)

                navegador.find_element(
                    By.XPATH,
                    "//img[contains(@src, 'logo-safrapay.jpg') and contains(@class, 'image_adquirentes_opacity')]",
                ).click()
                time.sleep(3)

                linha = navegador.find_element(
                    By.XPATH, "//tr[@role='row' and contains(., 'SAFRAPAY')]"
                )
                inputs = linha.find_elements(By.XPATH, ".//input")
                inputs[0].send_keys(get_ini("dados", f"{adquirente}_Afiliacao"))
                inputs[1].send_keys(get_ini("dados", f"{adquirente}_Logico"))
                time.sleep(3)

            case "Vero":
                navegador.find_element(
                    By.XPATH, "//*[@id='btn_outras_afiliacoes']"
                ).click()
                time.sleep(3)

                navegador.find_element(
                    By.XPATH,
                    "//img[contains(@src, 'logo_vero.png') and contains(@class, 'image_adquirentes_opacity')]",
                ).click()
                time.sleep(3)

                linha = navegador.find_element(
                    By.XPATH, "//tr[@role='row' and contains(., 'VERO')]"
                )
                inputs = linha.find_elements(By.XPATH, ".//input")
                inputs[0].send_keys(get_ini("dados", f"{adquirente}_Logico"))
                time.sleep(3)

            case "Pix Sicoob":
                navegador.find_element(
                    By.XPATH, "//*[@id='btn_outras_afiliacoes']"
                ).click()
                time.sleep(3)

                navegador.find_element(
                    By.XPATH,
                    "//img[contains(@src, 'sicoob-pix.jpg') and contains(@class, 'image_adquirentes')]",
                ).click()
                time.sleep(3)

                select_element = Select(
                    navegador.find_element(By.ID, "afl_tipo_regra[TiposdechavePix]")
                )
                select_element.select_by_value(get_ini("dados", "TipoChave"))
                time.sleep(3)

                navegador.find_element(
                    By.XPATH, "//*[@id='afl_dados_adicionais[ClientId]']"
                ).send_keys(get_ini("dados", "ClientID"))
                time.sleep(3)

                navegador.find_element(
                    By.XPATH, "//*[@id='afl_dados_adicionais[ChavePix]']"
                ).send_keys(get_ini("dados", "ChavePix"))
                time.sleep(3)

            case "Sipag":
                navegador.find_element(
                    By.XPATH, "//*[@id='btn_outras_afiliacoes']"
                ).click()
                time.sleep(3)

                navegador.find_element(
                    By.XPATH,
                    "//img[contains(@src, 'sipag.png') and contains(@class, 'image_adquirentes_opacity')]",
                ).click()
                time.sleep(3)

                linha = navegador.find_element(
                    By.XPATH, "//tr[@role='row' and contains(., 'SIPAG')]"
                )
                inputs = linha.find_elements(By.XPATH, ".//input")
                inputs[0].send_keys(get_ini("dados", f"{adquirente}_Afiliacao"))
                inputs[1].send_keys(get_ini("dados", f"{adquirente}_Logico"))
                time.sleep(3)

            case _:
                raise Exception(
                    f"Adquirente '{adquirente}' não reconhecida ou não mapeada!"
                )

def apenas_numeros(texto):
    return re.sub(r"\D", "", texto)



def configurar_logger(nome_logger='bot', nome_arquivo='bot.log'):
    log_format = '%(asctime)s - %(levelname)s - %(filename)s - %(funcName)s - %(message)s'
    
    if not logging.getLogger(nome_logger).hasHandlers():
        logging.basicConfig(
            filename=nome_arquivo,
            filemode='a',
            level=logging.INFO,
            format=log_format
        )
    
    return logging.getLogger(nome_logger)