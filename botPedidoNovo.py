from util import conectar_e_logar
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from resources import *
from util import *

import time

navegador = conectar_e_logar()


def DLL(navegador):
    navegador.find_element(By.XPATH, "//*[@id='produto_div']/div[1]/a").click()
    time.sleep(3)

    navegador.find_element(
        By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_2']"
    ).click()
    time.sleep(3)

    select_element = navegador.find_element(By.ID, "passo_3_quantidade_produto")
    Select(select_element).select_by_value(get_ini("dados", "QuantidadePDC"))
    time.sleep(3)

    for i in range(int(get_ini("dados", "QuantidadePDC"))):
        select_element = navegador.find_element(
            By.ID, f"passo_3_grid_sub_produtos_complemento{i}"
        )
        select = Select(select_element)
        select.select_by_visible_text("PayGo Dedicado Cliente Windows")
        time.sleep(3)

        select_element = navegador.find_element(
            By.ID, f"passo_3_grid_sub_produtos_atributo{i}"
        )
        select = Select(select_element)
        select.select_by_visible_text("PINPad OUTROS - Cliente ou empresa de terceiro")
        time.sleep(3)

    navegador.find_element(
        By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_3']"
    ).click()
    time.sleep(3)


def ControlPay(navegador, get_ini):
    navegador.find_element(By.XPATH, "//*[@id='produto_div']/div[2]/a").click()
    time.sleep(3)

    navegador.find_element(
        By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_2']"
    ).click()
    time.sleep(3)

    select_element = navegador.find_element(By.ID, "passo_3_quantidade_produto")
    Select(select_element).select_by_value(get_ini("dados", "QuantidadePDC"))
    time.sleep(3)

    for i in range(int(get_ini("dados", "QuantidadePDC"))):
        select_element = navegador.find_element(
            By.ID, f"passo_3_grid_sub_produtos_complemento{i}"
        )
        select = Select(select_element)
        select.select_by_visible_text("Paygo Windows Client")
        time.sleep(3)

        select_element = navegador.find_element(
            By.ID, f"passo_3_grid_sub_produtos_atributo{i}"
        )
        select = Select(select_element)
        select.select_by_visible_text("PINPad OUTROS - Cliente ou empresa de terceiro")
        time.sleep(3)

    navegador.find_element(
        By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_3']"
    ).click()
    time.sleep(3)


def Android(navegador, get_ini):
    navegador.find_element(By.XPATH, "//*[@id='produto_div']/div[1]/a").click()
    time.sleep(3)

    navegador.find_element(
        By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_2']"
    ).click()
    time.sleep(3)

    select_element = navegador.find_element(By.ID, "passo_3_quantidade_produto")
    Select(select_element).select_by_value(get_ini("dados", "QuantidadePDC"))
    time.sleep(3)

    for i in range(int(get_ini("dados", "QuantidadePDC"))):
        select_element = navegador.find_element(
            By.ID, f"passo_3_grid_sub_produtos_complemento{i}"
        )
        select = Select(select_element)
        select.select_by_visible_text("PayGo Dedicado Cliente Android")
        time.sleep(3)

        select_element = navegador.find_element(
            By.ID, f"passo_3_grid_sub_produtos_atributo{i}"
        )
        select = Select(select_element)
        select.select_by_visible_text("PINPad OUTROS - Cliente ou empresa de terceiro")
        time.sleep(3)

    navegador.find_element(
        By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_3']"
    ).click()
    time.sleep(3)


def Windows(navegador, get_ini):
    navegador.find_element(By.XPATH, "//*[@id='produto_div']/div[2]/a").click()
    time.sleep(3)

    navegador.find_element(
        By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_2']"
    ).click()
    time.sleep(3)

    select_element = navegador.find_element(By.ID, "passo_3_quantidade_produto")
    Select(select_element).select_by_value(get_ini("dados", "QuantidadePDC"))
    time.sleep(3)

    for i in range(int(get_ini("dados", "QuantidadePDC"))):
        select_element = navegador.find_element(
            By.ID, f"passo_3_grid_sub_produtos_complemento{i}"
        )
        select = Select(select_element)
        select.select_by_visible_text("Paygo Windows Client")
        time.sleep(3)

        select_element = navegador.find_element(
            By.ID, f"passo_3_grid_sub_produtos_atributo{i}"
        )
        select = Select(select_element)
        select.select_by_visible_text("PINPad OUTROS - Cliente ou empresa de terceiro")
        time.sleep(3)

    navegador.find_element(
        By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_3']"
    ).click()
    time.sleep(3)


def Smart_Pos(navegador, get_ini):
    navegador.find_element(By.XPATH, "//*[@id='produto_div']/div[3]/a").click()
    time.sleep(3)

    navegador.find_element(
        By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_2']"
    ).click()
    time.sleep(3)

    select_element = navegador.find_element(By.ID, "passo_3_quantidade_produto")
    Select(select_element).select_by_value(get_ini("dados", "QuantidadePDC"))
    time.sleep(3)

    for i in range(int(get_ini("dados", "QuantidadePDC"))):
        select_element = navegador.find_element(
            By.ID, f"passo_3_grid_sub_produtos_complemento{i}"
        )
        select = Select(select_element)
        select.select_by_visible_text("POS TEF Client Android")
        time.sleep(3)

        select_element = navegador.find_element(
            By.ID, f"passo_3_grid_sub_produtos_atributo{i}"
        )
        select = Select(select_element)
        select.select_by_visible_text("POS GERTEC GPOS 780")
        time.sleep(3)

    navegador.find_element(
        By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_3']"
    ).click()
    time.sleep(3)


navegador.find_element(By.XPATH, "//a[@id='sidebar_main_toggle']").click()
time.sleep(3)


navegador.find_element(
    By.XPATH, "//a[contains(@href, '/pedido/cadastro')]/ancestor::li[@class='branch']"
).click()
time.sleep(3)


navegador.find_element(By.XPATH, "//a[contains(@href, '/pedido/cadastro')]").click()
time.sleep(3)

navegador.find_element(By.XPATH, "//*[@id='passo_1_select_politica']").click()
time.sleep(3)

if get_ini("dados", "Produto") in ["DLL", "Control Pay", "Android"]:
    navegador.find_element(
        By.XPATH, "//*[@id='passo_1_select_politica']/option[3]"
    ).click()
elif get_ini("dados", "Produto") in ["Windows", "Smart Pos"]:
    navegador.find_element(
        By.XPATH, "//*[@id='passo_1_select_politica']/option[4]"
    ).click()
time.sleep(3)

navegador.find_element(
    By.XPATH, "//a[@name='button-avancar' and @rel='#form_passo_1']"
).click()
time.sleep(3)

if get_ini("dados", "Produto") == "DLL":
    DLL(navegador)
    Estabelecimento(navegador, get_ini)
    Adquirente(navegador, get_ini)
elif get_ini("dados", "Produto") == "Control Pay":
    ControlPay(navegador, get_ini)
    Estabelecimento(navegador, get_ini)
    Adquirente(navegador, get_ini)
elif get_ini("dados", "Produto") == "Android":
    Android(navegador, get_ini)
    Estabelecimento(navegador, get_ini)
    Adquirente(navegador, get_ini)
elif get_ini("dados", "Produto") == "Windows":
    Windows(navegador, get_ini)
    Estabelecimento(navegador, get_ini)
    Adquirente(navegador, get_ini)
elif get_ini("dados", "Produto") == "Smart Pos":
    Smart_Pos(navegador, get_ini)
    Estabelecimento(navegador, get_ini)
    Adquirente(navegador, get_ini)

navegador.find_element(By.XPATH, "//*[@id='form_passo_4']/nav/ul/li[2]/a").click()
time.sleep(3)

navegador.find_element(By.XPATH, "//*[@id='finalizar_pedido_enviar']").click()
time.sleep(5)
