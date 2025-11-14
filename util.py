from venv import logger
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import NoSuchElementException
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

    verificar = navegador.find_element(
        By.XPATH, "//*[@id='passo_4_endereco_entrega_contato']"
    )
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
            By.XPATH,
            "//*[@id='formulario_cadastro_contato']/div/div/div[7]/div/div/button",
        ).click()
        time.sleep(5)

        navegador.find_element(
            By.XPATH, "//*[@id='modal-pane-n1']/div/div/div[3]/button"
        ).click()
        time.sleep(3)


def clicar_adquirente(navegador, xpath_img, nome):
    try:
        elemento = navegador.find_element(By.XPATH, xpath_img)
        class_atual = elemento.get_attribute("class")

        if "image_adquirentes_opacity" in class_atual:
            navegador.execute_script("arguments[0].click();", elemento)
            logger.info(f"Imagem do {nome} estava apagada. Clique realizado.")
            time.sleep(2)
        else:
            logger.info(f"Imagem do {nome} já está visível. Pulando clique.")
    except NoSuchElementException:
        logger.warning(f"Imagem do {nome} não encontrada. Pulando clique.")


def preencher_campos(linha, valores, adquirente):
    try:
        inputs = linha.find_elements(By.XPATH, ".//input")
        for i, valor in enumerate(valores):
            if not inputs[i].get_attribute("value").strip():
                inputs[i].send_keys(valor)
                logger.info(f"Campo {i+1} do {adquirente} preenchido com {valor}.")
            else:
                logger.info(f"Campo {i+1} do {adquirente} já preenchido. Pulando.")
        time.sleep(2)
    except Exception as e:
        logger.error(f"Erro ao preencher campos do {adquirente}: {e}")



def Adquirente(navegador, get_ini):
    adquirentes = get_ini("dados", "Adquirente").split(",")
    navegador.find_element(By.XPATH, "//*[@id='btn_outras_afiliacoes']").click()
    time.sleep(2)

    for adquirente in adquirentes:
        adquirente = adquirente.strip()

        match adquirente:

            case "Rede":
                clicar_adquirente(navegador, "//img[contains(@src, 'rede_color.png')]", "Rede")
                try:
                    linha = navegador.find_element(By.XPATH, "//tr[@role='row' and contains(., 'REDE')]")
                    preencher_campos(linha, [get_ini("dados", "Rede_Logico")], "Rede")
                except NoSuchElementException:
                    logger.warning("Linha da Rede não encontrada. Pulando preenchimento...")

            case "Stone":
                clicar_adquirente(navegador, "//img[contains(@src, 'stone_color.png')]", "Stone")
                try:
                    linha = navegador.find_element(By.XPATH, "//tr[@role='row' and contains(., 'STONE')]")
                    preencher_campos(linha, [
                        get_ini("dados", "Stone_Afiliacao"),
                        get_ini("dados", "Stone_Logico")
                    ], "Stone")
                except NoSuchElementException:
                    logger.warning("Linha da Stone não encontrada. Pulando preenchimento...")

            case "Cielo":
                clicar_adquirente(navegador, "//img[contains(@src, 'cielo_color.png')]", "Cielo")
                try:
                    linha = navegador.find_element(By.XPATH, "//tr[@role='row' and contains(., 'CIELO')]")
                    preencher_campos(linha, [
                        get_ini("dados", "Cielo_Afiliacao"),
                        get_ini("dados", "Cielo_Logico")
                    ], "Cielo")
                except NoSuchElementException:
                    logger.warning("Linha da Cielo não encontrada. Pulando preenchimento...")

            case "Getnet":
                clicar_adquirente(navegador, "//img[contains(@src, 'getnet_color.png')]", "Getnet")
                try:
                    linha = navegador.find_element(By.XPATH, "//tr[@role='row' and contains(., 'GETNET')]")
                    preencher_campos(linha, [
                        get_ini("dados", "Getnet_Afiliacao"),
                        get_ini("dados", "Getnet_Logico")
                    ], "Getnet")
                except NoSuchElementException:
                    logger.warning("Linha da Getnet não encontrada. Pulando preenchimento...")

            case "Bin":
                clicar_adquirente(navegador, "//img[contains(@src, 'bin.png')]", "Bin")
                try:
                    linha = navegador.find_element(By.XPATH, "//tr[@role='row' and contains(., 'BIN')]")
                    preencher_campos(linha, [
                        get_ini("dados", "Bin_Afiliacao"),
                        get_ini("dados", "Bin_Logico")
                    ], "Bin")
                except NoSuchElementException:
                    logger.warning("Linha do Bin não encontrada. Pulando preenchimento...")

            case "PagSeguro":
                clicar_adquirente(navegador, "//img[contains(@src, 'logo_pagseguro.png')]", "PagSeguro")
                try:
                    linha = navegador.find_element(By.XPATH, "//tr[@role='row' and contains(., 'PagSeguro')]")
                    preencher_campos(linha, [get_ini("dados", "PagSeguro_Logico")], "PagSeguro")
                except NoSuchElementException:
                    logger.warning("Linha do PagSeguro não encontrada. Pulando preenchimento...")

            case "SafraPay":
                clicar_adquirente(navegador, "//img[contains(@src, 'logo-safrapay.jpg')]", "SafraPay")
                try:
                    linha = navegador.find_element(By.XPATH, "//tr[@role='row' and contains(., 'SAFRA')]")
                    preencher_campos(linha, [
                        get_ini("dados", "SafraPay_Afiliacao"),
                        get_ini("dados", "SafraPay_Logico")
                    ], "SafraPay")
                except NoSuchElementException:
                    logger.warning("Linha do SafraPay não encontrada. Pulando preenchimento...")

            case "Vero":
                clicar_adquirente(navegador, "//img[contains(@src, 'logo_vero.png')]", "Vero")
                try:
                    linha = navegador.find_element(By.XPATH, "//tr[@role='row' and contains(., 'VERO')]")
                    preencher_campos(linha, [get_ini("dados", "Vero_Logico")], "Vero")
                except NoSuchElementException:
                    logger.warning("Linha da Vero não encontrada. Pulando preenchimento...")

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
                clicar_adquirente(navegador, "//img[contains(@src, 'sipag.png')]", "Sipag")
                try:
                    linha = navegador.find_element(By.XPATH, "//tr[@role='row' and contains(., 'SIPAG')]")
                    preencher_campos(linha, [
                        get_ini("dados", "Sipag_Afiliacao"),
                        get_ini("dados", "Sipag_Logico")
                    ], "Sipag")
                except NoSuchElementException:
                    logger.warning("Linha do Sipag não encontrada. Pulando preenchimento...")
                    
            case "C6 Pay":
                clicar_adquirente(navegador, "//img[contains(@src, 'C6Pay.png')]", "C6 Pay")
                try:
                    linha = navegador.find_element(By.XPATH, "//tr[@role='row' and contains(., 'C6PAY')]")
                except NoSuchElementException:
                    logger.warning("Linha do C6 Pay não encontrada. Pulando preenchimento...")

            case _:
                raise Exception(f"Adquirente '{adquirente}' não reconhecida ou não mapeada!")



def apenas_numeros(texto):
    return re.sub(r"\D", "", texto)


def configurar_logger(nome_logger="bot", nome_arquivo="bot.log"):
    log_format = (
        "%(asctime)s - %(levelname)s - %(filename)s - %(funcName)s - %(message)s"
    )

    if not logging.getLogger(nome_logger).hasHandlers():
        logging.basicConfig(
            filename=nome_arquivo, filemode="a", level=logging.INFO, format=log_format
        )

    return logging.getLogger(nome_logger)
