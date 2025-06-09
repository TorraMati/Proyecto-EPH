# Proyecto Python – Guía de Instalación y Uso

**Integrantes del equipo:**

- Nicolás Lizarraga  
- Matías Torrallardona  
- Manuel Mallo Cariello  
- Bautista Bergelin Lucero  

---

##  Descripción del proyecto

Este proyecto consiste en el desarrollo de una herramienta interactiva para el análisis de datos provenientes de la Encuesta Permanente de Hogares (EPH), una fuente oficial de información estadística sobre las condiciones de vida de la población en Argentina.

---

##  Requisitos

- **Python**: versión 3.10 o superior  
- **Sistemas operativos compatibles**: Windows, Linux (macOS se supone que tambien pero no lo probamos) 

---

##  Instalación de Python

1. Ingresá a: https://www.python.org/downloads/  
2. Descargá la versión más reciente de **Python 3**.  
3. Durante la instalación, asegurate de **tildar la opción "Add Python to PATH"** antes de hacer clic en **"Install Now"**.  
4. Para verificar la instalación, abrí una terminal (o símbolo del sistema) y ejecutá:

   python --version

---

##  Cómo ejecutar un Jupyter Notebook (.ipynb)

Para ejecutar archivos `.ipynb` necesitás tener instalado **Jupyter Notebook** o **JupyterLab** en tu entorno.

### Instalación de Jupyter

En tu terminal, escribí:

   pip install notebook

### Ejecución de un notebook

1. Posicionate en el directorio donde se encuentra el archivo `.ipynb`. Podés usar el comando `cd` para cambiar de carpeta:

   cd ruta/del/directorio

2. Luego ejecutá:

   jupyter notebook

Esto abrirá una interfaz web desde la cual podés abrir y ejecutar el notebook.

### Entorno Virtual (opcional)

Si estás trabajando con un entorno virtual, **asegurese de activarlo** antes de ejecutar Jupyter.

### Dependencias

Si el notebook requiere bibliotecas adicionales, y no están instaladas, recibirás errores al ejecutar ciertas celdas. Podés instalar todas las dependencias necesarias ejecutando:

   pip install -r requirements.txt

---

##  Cómo ejecutar una aplicación de Streamlit

### Instalación de Streamlit

Si no tenés Streamlit instalado, abrí una terminal y ejecutá:

   pip install streamlit

### Ejecución de la aplicación

1. Navegá hasta el directorio donde está tu archivo principal de la aplicación:

   cd streamlit

2. Ejecutá la aplicación con:

   streamlit run main.py

### Dependencias

Verificá que estén instaladas todas las bibliotecas necesarias. Si usás un archivo `requirements.txt`, podés instalar todo con:

   pip install -r requirements.txt

---

##  Licencia

Este proyecto está licenciado bajo los términos de la **Licencia Apache 2.0**.  
Podés consultar el texto completo en el archivo `LICENSE` incluido en este repositorio, o directamente en:  
https://www.apache.org/licenses/LICENSE-2.0
