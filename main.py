import os
import logging
from time import sleep
from pathlib import Path
from typing import Iterable
from threading import Thread
from datetime import datetime

from dotenv import load_dotenv
from openpyxl import Workbook
from openpyxl.styles import PatternFill

# Carregando as variáveis de ambiente
# load_dotenv(".env")
MAIN_DIR = Path(os.environ.get("PRODUCTS_DIR", r"\\192.168.0.238\FotosPC\produto"))
REPORTS_DIR = os.environ.get("REPORTS_DIR", "relatorios")

# Cria variáveis iniciais
linhas = []
threads = []

print()

def load_bar() -> None:
    """
    Gera uma barra de carregamento para que o usuário possa acompanhar o progresso da analise.
    """
    bars_progress = ("\\", "|", "/", "-")

    while True:
        for bar in bars_progress:
            print(f"\r{bar} - {len(threads)}", end="")
            sleep(0.5)

def search_folder(folder: Path) -> None:
    """
    Navega pela pasta, criando threads para buscar analisar outras pastas e categorizando todos os arquivos localizados nas pastas

    :param folder (Path): caminho para pastas que será analisada
    """
    name_peca = folder.name
    imagens = 0
    formatos = set()
    arquivos = set()
    sizes = []
    same_files = False

    for file in folder.iterdir():
        if file.is_dir():
            thread = Thread(target=search_folder, args=(file,), daemon=True)
            threads.append(thread)
            thread.start()
            continue

        size = os.path.getsize(file)

        imagens += 1
        formatos.add(file.suffix.lower())
        arquivos.add(file.name.lower())

        if size in sizes: same_files = True

        sizes.append(size)

    if len(folder.parts) < 5:
        return

    line = [name_peca, imagens, ", ".join(formatos), ", ".join(arquivos), str(folder.absolute())]

    if not folder.name.isdigit() or len(folder.parts) > 5:
        line.append("nao")
    else:
        line.append("sim")

    if same_files:
        line.append("sim")
    else:
        line.append("nao")

    linhas.append(line)

def make_sheet(lines: Iterable[Iterable]) -> str:
    """
    Cria uma planilha com as linhas informados e retorna o caminho para o arquivo

    :param lines (Iterable): as linhas que serão inseridas, os valores das listas precisa ser um objeto iteravel
    :return (str): caminho para o arquivo criado
    """
    if not isinstance(lines, Iterable) or isinstance(lines, str):
        raise TypeError("As linhas precisa ser um iteravel.")

    titles = ("Peca", "Quantidade", "Formatos", "Arquivos", "Caminho", "Caminho Valido", "Arquivos Iguais")
    background_color = PatternFill(fill_type="solid", fgColor="B8CCE4")

    wb = Workbook()
    sheet = wb.active

    sheet.append(titles)
    for column in range(1, len(titles)+1):
        sheet.cell(1, column).fill = background_color

    for i, line in enumerate(lines, start=2):
        if len(line) != len(titles):
            raise ValueError(f"Linha passada não possui {len(titles)} colunas")
        sheet.append(line)

    download_dir = os.path.abspath(
        REPORTS_DIR
    )

    file_dir = os.path.join(
        download_dir,
        "relatorio_pecas_{}.xlsx".format(datetime.now().strftime("%Y%m%dT%H%M%S"))
    )

    os.makedirs(download_dir, exist_ok=True)
    wb.save(file_dir)
    wb.close()

    return file_dir

def main():
    if not os.access(MAIN_DIR, os.W_OK):
        input("Usuário não possui permissão para acessar a pasta de fotos")
        return

    print("Analisando pastas ...")

    Thread(target=load_bar, daemon=True).start()

    search_folder(MAIN_DIR)

    for t in threads:
        t.join()

    file_name = make_sheet(linhas)
    os.startfile(file_name)

if __name__ == '__main__':
    try:
        main()
    except:
        logging.basicConfig(filename="erros.log")
        logging.exception("Falha ao executar", exc_info=True)
        input("Ocorreu um erro, pressione <enter> para finalizar")
