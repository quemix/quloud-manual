# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Quloud Manual'
copyright = '2026, Quemix Inc'
author = 'Quemix inc'
version = 'ver.7.0.3'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = ['sphinx.ext.mathjax', 'sphinx.ext.githubpages', 'sphinx_last_updated_by_git']
# extensions = ['sphinx.ext.mathjax', 'sphinx_rtd_theme']

templates_path = ['_templates']
exclude_patterns = [
    '_build', 'docs', 'Thumbs.db', '.DS_Store', '.venv',
    'source/_generated', 'meta', 'tools', 'README.md',
    # 英語版は en/conf.py で別にビルドする（make strict）。ここで拾うと日本語版に混ざる。
    'en',
]

language = 'ja'

numfig = True
numfig_secnum_depth = 1
#math_number_all = True 
#math_numfig = True
#math_eqref_format = "Eq.{number}"

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

import sphinx_rtd_theme
html_theme = 'sphinx_rtd_theme'
# html_theme_path = [sphinx_rtd_theme.get_html_theme_path()]
html_static_path = ['_static']
# 本番リポジトリ（このリポジトリ）は CNAME を置いて独自ドメイン
# （manual.quloud-platform.quemix.com）を宣言する。stg 版
# （quemix/quloud-manual-stg）は quemix.github.io/quloud-manual-stg/ で公開するため
# 代わりに robots.txt を配っており、ここが唯一 stg と恒久的に食い違う設定。
html_extra_path = ['CNAME']
html_style = 'css/my_theme.css'
#html_logo = '_static/Quloud_A_color.png'
html_title = ''
html_short_title = 'aa'
html_theme_options = {
    # 'logo_only': True,
    # 'sticky_navigation': True,
    # 'titles_only': True,
    # 'display_version': True,
    # 'flyout_display': 'attached',
    # 'version_selector': True,
    # 'language_selector': True,
    # 'collapse_navigation': True,
}
html_last_updated_fmt = '%b %d, %Y'
html_favicon = 'source/images/favicon/Quloud_B.png'
html_show_sphinx = False

# サイドバーの言語の切り替え（_templates/layout.html）。英語版は en/ の下にある。
html_context = {
    'lang_switch': {
        'caption': '言語',
        'label': 'English',
        'prefix': 'en/',
        'up': 0,
        'hreflang': 'en',
    },
}
