import os
import threading
import time
from dataclasses import dataclass
from typing import List, Callable, Optional

import customtkinter as ctk
from tkinter import filedialog, messagebox

from openpyxl import load_workbook

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# ==============================
# SELETORES DOS CAMPOS DO SITE
# (AJUSTE CONFORME O HTML DO SISTEMA)
# ==============================

# Campo Nome
SELECTOR_NOME = (By.XPATH, '//*[@id="cliente"]')  
# Exemplo alternativo: (By.NAME, "nomeCliente")

# Campo CPF
SELECTOR_CPF = (By.ID, "cpf")

# Campo Email
SELECTOR_EMAIL = (By.ID, "email")

# Campo Salário
SELECTOR_SALARIO = (By.ID, "salario")

# Botão Enviar
SELECTOR_BOTAO_ENVIAR = (By.CSS_SELECTOR, "button[type='submit']")



# ==============================
# CONFIGURAÇÕES GERAIS
# ==============================

URL_SISTEMA = "Site"  # ajuste se necessário

# Caminho do driver do Chrome (ajuste para seu ambiente)
# Exemplo no Windows: r"C:\drivers\chromedriver.exe"
CHROME_DRIVER_PATH = r"chromedriver.exe"


# ==============================
# MODELO DE DADO (LINHA DA PLANILHA)
# ==============================

@dataclass
class RegistroPlanilha:
    # Ajuste esses campos de acordo com as colunas reais da sua planilha
    # Exemplo: A: nome, B: cpf, C: email, D: salario
    nome: str
    cpf: str
    email: str
    salario: float


# ==============================
# LEITURA DA PLANILHA (OPENPYXL)
# ==============================

def carregar_registros_do_excel(caminho: str) -> List[RegistroPlanilha]:
    if not os.path.exists(caminho):
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho}")

    wb = load_workbook(caminho, data_only=True)
    ws = wb.active  # primeira aba

    registros: List[RegistroPlanilha] = []

    # Supondo que a primeira linha é cabeçalho
    for row in ws.iter_rows(min_row=2, values_only=True):
        if all(cell is None for cell in row):
            continue  # pula linhas completamente vazias

        # Ajuste o índice das colunas de acordo com a sua planilha
        nome = str(row[0]).strip() if row[0] is not None else ""
        cpf = str(row[1]).strip() if row[1] is not None else ""
        email = str(row[2]).strip() if row[2] is not None else ""
        salario_raw = row[3] if len(row) > 3 else 0

        try:
            salario = float(salario_raw) if salario_raw is not None else 0.0
        except ValueError:
            salario = 0.0

        registros.append(RegistroPlanilha(
            nome=nome,
            cpf=cpf,
            email=email,
            salario=salario
        ))

    if not registros:
        raise ValueError("Nenhum registro válido encontrado na planilha.")

    return registros


# ==============================
# BOT SELENIUM
# ==============================

class DevAprenderBot:
    def __init__(self, driver_path: str, url: str, log_fn: Callable[[str], None]):
        self.driver_path = driver_path
        self.url = url
        self.driver: Optional[webdriver.Chrome] = None
        self.log = log_fn

    def iniciar(self):
        options = webdriver.ChromeOptions()
        # options.add_argument("--headless=new")  # se quiser rodar sem abrir janela
        service = Service(self.driver_path)
        self.driver = webdriver.Chrome(service=service, options=options)
        self.driver.maximize_window()
        self.log("Navegador iniciado.")

    def abrir_sistema(self):
        assert self.driver is not None, "Driver não inicializado"
        self.driver.get(self.url)
        self.log(f"Acessando o sistema: {self.url}")

        # Aguarda algum elemento principal da página para garantir carregamento
        wait = WebDriverWait(self.driver, 20)
        # TODO: AJUSTAR seletor abaixo para um elemento que exista na página principal
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        self.log("Sistema carregado.")

    def preencher_formulario(self, registro: RegistroPlanilha):
        assert self.driver is not None, "Driver não inicializado"
        wait = WebDriverWait(self.driver, 20)

        # ===== NOME =====
        campo_nome = wait.until(
            EC.element_to_be_clickable(SELECTOR_NOME)
        )
        campo_nome.clear()
        campo_nome.send_keys(registro.nome)

        # ===== CPF =====
        campo_cpf = wait.until(
            EC.element_to_be_clickable(SELECTOR_CPF)
        )
        campo_cpf.clear()
        campo_cpf.send_keys(registro.cpf)

        # ===== EMAIL =====
        campo_email = wait.until(
            EC.element_to_be_clickable(SELECTOR_EMAIL)
        )
        campo_email.clear()
        campo_email.send_keys(registro.email)

        # ===== SALÁRIO =====
        campo_salario = wait.until(
            EC.element_to_be_clickable(SELECTOR_SALARIO)
        )
        campo_salario.clear()
        campo_salario.send_keys(str(registro.salario))

        # ===== BOTÃO ENVIAR =====
        botao_enviar = wait.until(
            EC.element_to_be_clickable(SELECTOR_BOTAO_ENVIAR)
        )
        botao_enviar.click()

        self.log(f"Registro enviado: {registro.nome} / {registro.cpf}")
        time.sleep(1)


    def fechar(self):
        if self.driver is not None:
            self.driver.quit()
            self.log("Navegador encerrado.")


# ==============================
# INTERFACE GRÁFICA (CUSTOMTKINTER)
# ==============================

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.title("Automação Contábil - DevAprender")
        self.geometry("800x500")
        self.resizable(False, False)

        self.caminho_planilha: Optional[str] = None
        self.thread_automacao: Optional[threading.Thread] = None
        self.rodando = False

        self._construir_layout()

    # ------------- Layout -------------
    def _construir_layout(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Cabeçalho
        frame_top = ctk.CTkFrame(self)
        frame_top.grid(row=0, column=0, sticky="ew", padx=10, pady=10)

        label_titulo = ctk.CTkLabel(
            frame_top,
            text="Automação de Cadastro Contábil",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        label_titulo.pack(side="left", padx=10, pady=10)

        # Corpo (esquerda: controles / direita: log)
        frame_body = ctk.CTkFrame(self)
        frame_body.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 10))
        frame_body.grid_columnconfigure(0, weight=0)
        frame_body.grid_columnconfigure(1, weight=1)
        frame_body.grid_rowconfigure(0, weight=1)

        # --- Controles ---
        frame_controls = ctk.CTkFrame(frame_body)
        frame_controls.grid(row=0, column=0, sticky="ns", padx=(10, 10), pady=10)

        self.label_planilha = ctk.CTkLabel(
            frame_controls,
            text="Nenhuma planilha selecionada",
            wraplength=200,
            justify="left"
        )
        self.label_planilha.pack(padx=10, pady=(10, 5))

        btn_selecionar = ctk.CTkButton(
            frame_controls,
            text="Selecionar planilha (.xlsx)",
            command=self.selecionar_planilha
        )
        btn_selecionar.pack(padx=10, pady=5, fill="x")

        self.btn_iniciar = ctk.CTkButton(
            frame_controls,
            text="Iniciar automação",
            state="disabled",
            command=self.iniciar_automacao
        )
        self.btn_iniciar.pack(padx=10, pady=(10, 5), fill="x")

        self.progress = ctk.CTkProgressBar(frame_controls)
        self.progress.set(0)
        self.progress.pack(padx=10, pady=(10, 5), fill="x")

        self.label_status = ctk.CTkLabel(
            frame_controls,
            text="Status: Aguardando...",
            wraplength=200,
            justify="left"
        )
        self.label_status.pack(padx=10, pady=(5, 10))

        # --- Log ---
        frame_log = ctk.CTkFrame(frame_body)
        frame_log.grid(row=0, column=1, sticky="nsew", padx=(0, 10), pady=10)
        frame_log.grid_rowconfigure(0, weight=1)
        frame_log.grid_columnconfigure(0, weight=1)

        self.text_log = ctk.CTkTextbox(frame_log)
        self.text_log.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

    # ------------- Funções GUI -------------

    def log(self, mensagem: str):
        self.text_log.insert("end", f"{mensagem}\n")
        self.text_log.see("end")
        self.update_idletasks()

    def selecionar_planilha(self):
        caminho = filedialog.askopenfilename(
            title="Selecione a planilha de dados",
            filetypes=[("Planilhas Excel", "*.xlsx")]
        )
        if caminho:
            self.caminho_planilha = caminho
            nome = os.path.basename(caminho)
            self.label_planilha.configure(text=f"Planilha selecionada:\n{nome}")
            self.btn_iniciar.configure(state="normal")
            self.log(f"Planilha selecionada: {caminho}")

    def iniciar_automacao(self):
        if not self.caminho_planilha:
            messagebox.showwarning("Atenção", "Selecione uma planilha primeiro.")
            return

        if not os.path.exists(CHROME_DRIVER_PATH):
            messagebox.showerror(
                "Erro",
                f"Driver do Chrome não encontrado.\nAjuste CHROME_DRIVER_PATH em main.py.\nValor atual: {CHROME_DRIVER_PATH}"
            )
            return

        if self.rodando:
            messagebox.showinfo("Info", "Automação já está em execução.")
            return

        self.rodando = True
        self.btn_iniciar.configure(state="disabled")
        self.progress.set(0)
        self.label_status.configure(text="Status: Iniciando automação...")
        self.log("Iniciando automação...")

        # roda em thread para não travar a interface
        self.thread_automacao = threading.Thread(target=self._executar_automacao, daemon=True)
        self.thread_automacao.start()

    def _executar_automacao(self):
        try:
            registros = carregar_registros_do_excel(self.caminho_planilha)
        except Exception as e:
            self._finalizar_com_erro(f"Erro ao ler planilha: {e}")
            return

        total = len(registros)
        self._atualizar_status_ui(f"{total} registros encontrados na planilha.")

        bot = DevAprenderBot(
            driver_path=CHROME_DRIVER_PATH,
            url=URL_SISTEMA,
            log_fn=lambda msg: self._log_thread_safe(msg),
        )

        try:
            bot.iniciar()
            bot.abrir_sistema()

            for i, registro in enumerate(registros, start=1):
                if not self.rodando:
                    break

                try:
                    bot.preencher_formulario(registro)
                except Exception as e:
                    self._log_thread_safe(f"Erro ao processar registro {i}: {e}")
                finally:
                    progresso = i / total
                    self._atualizar_progresso_ui(progresso)
                    self._atualizar_status_ui(f"Processando registro {i}/{total}...")
                    time.sleep(0.3)

            self._log_thread_safe("Automação concluída.")
            self._atualizar_status_ui("Status: Automação concluída.")
        except Exception as e:
            self._finalizar_com_erro(f"Erro durante automação: {e}")
        finally:
            bot.fechar()
            self._finalizar_ok()

    # ------------- Helpers thread-safe -------------

    def _log_thread_safe(self, msg: str):
        self.after(0, lambda: self.log(msg))

    def _atualizar_progresso_ui(self, valor: float):
        self.after(0, lambda: self.progress.set(valor))

    def _atualizar_status_ui(self, texto: str):
        self.after(0, lambda: self.label_status.configure(text=texto))

    def _finalizar_ok(self):
        def _fim():
            self.rodando = False
            self.btn_iniciar.configure(state="normal")
        self.after(0, _fim)

    def _finalizar_com_erro(self, mensagem: str):
        def _fim():
            self.rodando = False
            self.btn_iniciar.configure(state="normal")
            self.label_status.configure(text="Status: Erro na automação.")
            self.log(mensagem)
            messagebox.showerror("Erro", mensagem)
        self.after(0, _fim)


# ==============================
# MAIN
# ==============================

if __name__ == "__main__":
    app = App()
    app.mainloop()
