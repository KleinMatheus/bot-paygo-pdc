# Bot PayGo PDC

Automação em Python e Selenium para rotinas de PDC (ponto de captura): abertura de pedidos, cadastro no Sistema TEF e cancelamentos.

## Funcionalidades

| Opção | Bot | O que faz |
|---|---|---|
| 1 | `botPedidoNovo.py` | Abre um pedido, preenche produto, estabelecimento e adquirentes e envia |
| 2 | `botCadastroSistemaTEF.py` | Cadastra cliente, afiliações, aplicação e PDCs no Sistema TEF |
| 3 | `botCancelamentoIntegral.py` | Cancela todos os PDCs de um inventário |
| 4 | `botCancelamentoParcial.py` | Cancela apenas os PDCs informados |

## Requisitos

- Python 3.10 ou superior
- Google Chrome
- Acesso aos sistemas usados pelos bots

## Instalação

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install "selenium>=4.6" python-dotenv
```

## Configuração

Crie os dois arquivos abaixo na raiz do projeto. Ambos estão no `.gitignore` e **não devem ser versionados**.

### `.env`

```env
LOGIN=seu_usuario
SENHA=sua_senha
LOGINSistemaTEF=seu_usuario_tef
SENHASistemaTEF=sua_senha_tef
```

### `cliente.ini`

A seção `[dados]` é usada pelas opções 1, 3 e 4. A seção `[cadastro_tef]` é usada pela opção 2. Os valores abaixo são fictícios.

```ini
[dados]
CNPJ = 00.000.000/0000-00
Produto = Windows
QuantidadePDC = 1
NomeCliente = Nome do Contato
EmailCliente = contato@exemplo.com
DDDCliente = 11
TelefoneCliente = 900000000
Adquirente = Stone,Rede
Stone_Afiliacao = 000000
Stone_Logico = 000000
Rede_Logico = 000000

# Cancelamentos
MotivoCancelamento = Texto exato da opção na tela
DataCancelamento = 01/01/2027

# Apenas cancelamento parcial
Id_pedido = 000000
Produto_Parcial = Nome exato do produto na tela
PDC = 000001,000002

[cadastro_tef]
CNPJ = 00.000.000/0000-00
CNPJ_SH = 00000000000000
Fantasia = Nome Fantasia
NomeCliente = Nome do Contato
EmailCliente = contato@exemplo.com
CelularCliente = 11900000000
TelefoneCliente =
Produto = Windows
Adquirente = Stone
stone_afiliacao = 000000
stone_logico = 000000
Id_pedido = 000000
QuantidadePDC = 1
PDC = 000001
Status_PDC = Texto do status
000001_Insalacao = 000000
000001_Senha = senha
```

Observações:

- **Produtos aceitos:** `DLL`, `Control Pay`, `Android`, `Windows` e `Smart Pos`.
- **Adquirentes (opção 1):** `Rede`, `Stone`, `Cielo`, `Getnet`, `Bin`, `PagSeguro`, `SafraPay`, `Vero`, `Sipag`, `C6 Pay` e `Pix Sicoob`. Rede, PagSeguro e Vero usam só `_Logico`; C6 Pay é apenas selecionado.
- **Pix Sicoob** exige também `TipoChave`, `ClientID` e `ChavePix`.
- **Adquirentes (opção 2):** para cada um, informe `nome_afiliacao` e `nome_logico`, trocando espaços por `_`.
- **`_Insalacao` e `_Senha`:** necessários para `Control Pay` e `Windows`, um par por PDC. Escreva `Insalacao` exatamente assim, pois é o nome que o código procura.
- O caractere `%` precisa ser escrito como `%%` no `cliente.ini`.

## Uso

Na raiz do projeto, com o ambiente virtual ativado:

```bash
python main.py
```

Escolha a opção no menu. Use `0` para sair.

> **Atenção:** os bots enviam pedidos, gravam cadastros e solicitam cancelamentos sem pedir confirmação. Revise o `cliente.ini` antes de executar.

## Logs

Cada bot grava o seu arquivo: `Bot-Pedido-Novo.log`, `Bot-Cadastro-TEF.log`, `Bot-Cancelamento-Integral.log` e `Bot-Cancelamento-Parcial.log`.

## Estrutura

```
main.py                       # menu
util.py                       # login, preenchimento, adquirentes e logger
resources.py                  # leitura do cliente.ini
botPedidoNovo.py
botCadastroSistemaTEF.py
botCancelamentoIntegral.py
botCancelamentoParcial.py
```

## Limitações

- Os seletores dependem do layout atual das telas (XPath e `tabindex`). Mudanças nas páginas podem quebrar os bots.
- Há esperas fixas (`time.sleep`), então uma conexão lenta pode causar falhas.
