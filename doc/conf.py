# -*- coding: utf-8 -*-
# Sphinx configuration of the Business API Ecosystem documentation, built by Read the Docs (see .readthedocs.yaml).

extensions = ['myst_parser']
myst_heading_anchors = 3
source_suffix = {'.md': 'markdown'}
root_doc = 'index'
exclude_patterns = ['_build']

project = 'Business API Ecosystem'
copyright = '2016'
version = 'latest'
release = 'latest'

pygments_style = 'sphinx'
html_theme = 'sphinx_rtd_theme'
html_title = 'Business API Ecosystem'
htmlhelp_basename = 'biz-ecosystem'
# FIWARE styles, loaded after the theme's own stylesheets
html_css_files = [
    'https://www.fiware.org/style/fiware_readthedocs.css',
    'https://www.fiware.org/style/fiware_readthedocs_publication.css',
]

# XeLaTeX supports the Unicode characters used in the guides, such as arrows, in the PDF version
latex_engine = 'xelatex'
latex_documents = [
    ('index', 'biz-ecosystem.tex', 'Business API Ecosystem Documentation', '', 'manual'),
]
