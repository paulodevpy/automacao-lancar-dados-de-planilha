# 🚀 Automação de Lançamento de Dados via Planilha (Python + Selenium + GUI)

Projeto completo de **automação profissional em Python** que realiza o **preenchimento automático de formulários web a partir de dados de uma planilha Excel**, com:

✅ Interface gráfica moderna  
✅ Leitura automática de planilhas  
✅ Automação via navegador  
✅ Barra de progresso  
✅ Log em tempo real  
✅ Download automático do ChromeDriver  

---

## 🎯 Objetivo do Projeto

Automatizar o processo de **lançamento de dados em sistemas web**, eliminando tarefas manuais repetitivas e reduzindo erros humanos.

Ideal para:
- Escritórios contábeis
- Setor administrativo
- Cadastro de clientes
- Sistemas internos corporativos
- Digitação em massa via planilhas

---

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- **Selenium** – automação do navegador
- **OpenPyXL** – leitura de planilhas Excel
- **CustomTkinter** – interface gráfica moderna
- **PowerShell** – automação de setup (ChromeDriver)

---

## 🖥️ Interface da Aplicação

A aplicação possui:
- Botão para selecionar a planilha `.xlsx`
- Botão para iniciar automação
- Barra de progresso
- Painel de log em tempo real

Tudo em uma interface gráfica elegante.

---

## 📂 Estrutura do Projeto

```bash
automacao-lancar-dados-de-planilha/
│
├── main.py                  # Aplicação principal (GUI + automação)
├── baixar_chromedriver.ps1  # Script para baixar o ChromeDriver compatível
├── requirements.txt         # Dependências do projeto
├── README.md                # Documentação do projeto
└── .gitignore               # Arquivos/pastas ignorados no Git
```

---

## ⚙️ Como Executar o Projeto

**1️⃣ Clonar o repositório**
```bash
git clone https://github.com/SEU_USUARIO/automacao-lancar-dados-de-planilha.git
cd automacao-lancar-dados-de-planilha
```

**2️⃣ Baixar automaticamente o ChromeDriver (PowerShell)**
No Windows, abra o PowerShell dentro da pasta do projeto e execute:
```bash
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
.\baixar_chromedriver.ps1
```

O script irá:
Detectar a versão instalada do Google Chrome
Baixar o ChromeDriver compatível
Extrair e salvar o arquivo chromedriver.exe na pasta do projeto

**3️⃣ (Opcional) Criar e ativar um ambiente virtual**
```bash
python -m venv venv
venv\Scripts\activate
```

**4️⃣ Instalar as dependências**
```bash
pip install -r requirements.txt
```

**5️⃣ Executar a aplicação**
```bash
python main.py
```

## 📊 Estrutura da Planilha

A planilha Excel esperada segue o seguinte formato (colunas de exemplo):

| Nome | CPF | Email | Salário |
|------|-----|--------|---------|

- A primeira linha é considerada como **cabeçalho**
- A partir da segunda linha, cada linha representa **um registro a ser lançado no sistema**

> **Observação:** o código pode ser facilmente adaptado para outras estruturas de planilha e outros campos.

---

## 🔧 Como ajustar os campos para outro sistema web

Caso o site que você deseja automatizar use nomes de campos diferentes, basta ajustar os seletores no início do arquivo `main.py`.

### Passo a passo para encontrar os seletores corretos:

1. Abra o sistema no navegador  
2. Clique com o botão direito sobre o campo desejado  
3. Clique em **Inspecionar**  
4. Verifique o atributo mais adequado do campo, como:  
   - `id`
   - `name`
   - `placeholder`
5. Altere apenas as variáveis no início do arquivo, por exemplo:

```python
SELECTOR_NOME = (By.ID, "nome")
SELECTOR_CPF = (By.ID, "cpf")
SELECTOR_EMAIL = (By.ID, "email")
SELECTOR_SALARIO = (By.ID, "salario")
SELECTOR_BOTAO_ENVIAR = (By.CSS_SELECTOR, "button[type='submit']")
```

---

## 🌐 Automação no Sistema Web

- A aplicação utiliza **Selenium** para:
  - Abrir o navegador
  - Acessar o sistema web
  - Preencher automaticamente o formulário com os dados da planilha
- Os seletores (como `By.NAME`, `By.ID`, `By.CSS_SELECTOR`) podem ser ajustados no código para se adequar ao HTML do sistema que você deseja automatizar.

---

## 🖥 Interface Gráfica (CustomTkinter)

A interface oferece:

- Botão para selecionar a planilha `.xlsx`
- Botão para iniciar a automação
- Barra de progresso indicando o andamento do processamento
- Área de log com mensagens em tempo real sobre a execução

---

## ✅ Destaques do Projeto

- Automação real de um fluxo comum no dia a dia corporativo
- Interface gráfica amigável para usuários não técnicos
- Código organizado e separado por responsabilidades:
  - Leitura de planilha
  - Automação web
  - Interface gráfica
- Script de setup para download automático do ChromeDriver
- Fácil reutilização e adaptação para outros sistemas web e estruturas de dados

---

## 👨‍💻 Autor

**PauloDevPy**

Projeto focado em automação com Python, soluções para rotinas administrativas e integração entre planilhas e sistemas web.

---

## ⭐ Contribuição

Se este projeto foi útil para você:

- Deixe uma **estrela** ⭐ no repositório  
- Fique à vontade para abrir **issues** ou enviar **pull requests** com melhorias
