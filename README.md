Nicolas Lizarraga
Matias Torrallardona
MANUEL MALLO CARIELLO 
Bautista Bergelin Lucero
--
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

Navega hasta el directorio de la aplicación Streamlit con: cd code/streamlit/pages

 Luego ejecuta en terminal: streamlit run inicio.py
    o reemplaza inicio.py por la pagina que desees ejecutar.

Dependencias: Asegúrate de que todas las bibliotecas que utiliza tu aplicación Streamlit estén instaladas en tu entorno Python. Si preferiste descargar las dependencias desde pip install -r requirements.txt, esto ya esta cubierto. 