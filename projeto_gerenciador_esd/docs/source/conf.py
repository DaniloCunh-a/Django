# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os
import sys
import django

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Gerenciador ESD'
copyright = '2024, Seu Nome'
author = 'Seu Nome'

# -- Path setup --------------------------------------------------------------

# Adiciona a raiz do projeto ao path do Python para que o Sphinx encontre os módulos.
sys.path.insert(0, os.path.abspath('../..'))

# Configura o Django para que o Sphinx possa importar os modelos e outras partes do app.
os.environ['DJANGO_SETTINGS_MODULE'] = 'projeto_gerenciador_esd.settings'
django.setup()

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    'sphinx.ext.autodoc',  # Gera documentação a partir de docstrings.
    'sphinx.ext.napoleon', # Suporte para docstrings no estilo Google e NumPy.
    'sphinx.ext.viewcode', # Adiciona links para o código fonte.
]

templates_path = ['_templates']
exclude_patterns = []

language = 'pt_BR'

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']

# -- Autodoc settings --------------------------------------------------------

autodoc_default_options = {
    'members': True,
    'undoc-members': True,
    'private-members': False,
    'special-members': '__init__',
    'show-inheritance': True,
}