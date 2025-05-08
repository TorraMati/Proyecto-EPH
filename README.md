Nicolas Lizarraga
Matias Torrallardona
MANUEL MALLO CARIELLO 
Bautista Bergelin Lucero
--

Instalacion de python:
-Ingresá a https://www.python.org/downloads/
-Descargá la versión más reciente de Python 3.
-Durante la instalación, asegurate de tildar la opción "Add Python to PATH" antes de hacer clic en "Install Now".
-Verificá la instalación abriendo una terminal (o símbolo del sistema) y ejecutando: python --version

Instrucciones para Ejecutar un Jupyter Notebook (.ipynb)

Para ejecutar un archivo .ipynb, necesitas tener instalado Jupyter Notebook o JupyterLab en tu entorno. Lo podes descargar de esta forma:
    pip install notebook

Jupyter Notebook: En tu terminal posicionate en el directorio que contiene tu archivo .ipynb (puedes usar el comando cd para cambiar de directorio) y luego ejecuta:

    jupyter notebook

Entorno Virtual: Si estás trabajando en un proyecto con dependencias específicas, asegúrate de haber activado el entorno virtual correcto antes de ejecutar Jupyter.
Dependencias: Si el notebook utiliza bibliotecas que no están instaladas en tu entorno, recibirás errores al ejecutar las celdas correspondientes. Deberás instalar las dependencias necesarias usando pip install -r requirements.txt

--------------------------------------------------------

Instrucciones para Ejecutar una Aplicación de Streamlit:

Si no contas con streamlit descargado, en tu terminal escribe:
    pip install streamlit

Navega hasta el directorio de la aplicación Streamlit con: cd streamlit

 Luego ejecuta en terminal: streamlit run inicio.py

Dependencias: Asegúrate de que todas las bibliotecas que utiliza tu aplicación Streamlit estén instaladas en tu entorno Python. Si preferiste descargar las dependencias desde pip install -r requirements.txt, esto ya esta cubierto. 

Este proyecto está licenciado bajo los términos de la Licencia Apache 2.0. Podés ver el texto completo de la licencia en el archivo LICENSE incluido en este repositorio, o en https://www.apache.org/licenses/LICENSE-2.0.