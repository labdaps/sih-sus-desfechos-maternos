"""Executa um notebook fora do Colab e grava as saídas no próprio arquivo.

Uso: python scripts/executar_notebook.py notebooks/campos_01_completude.ipynb
Requer PCDAS_USER e PCDAS_PWD nas variáveis de ambiente.
"""
import asyncio
import os
import sys

import nbformat
from jupyter_client.manager import KernelManager
from nbclient import NotebookClient

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

caminho = os.path.abspath(sys.argv[1])
nb = nbformat.read(caminho, as_version=4)
# usa o mesmo Python que executa este script, qualquer que seja o kernel "python3" registrado na máquina
km = KernelManager(kernel_name="python3")
km.kernel_spec.argv[0] = sys.executable
cliente = NotebookClient(nb, km=km, timeout=None, resources={"metadata": {"path": os.path.dirname(caminho)}})
try:
    cliente.execute()
    print("concluído:", caminho)
finally:
    nbformat.write(nb, caminho)
