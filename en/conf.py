# 英語版の Sphinx 設定。日本語版の ../conf.py を読み込み、英語版に要る差分だけを上書きする。
# 版数（version）などは日本語版の conf.py の 1 箇所を直せば日英両方に効く。
from pathlib import Path

_root_conf = Path(__file__).resolve().parent.parent / 'conf.py'
_shared = {'__file__': str(_root_conf)}
exec(compile(_root_conf.read_text(encoding='utf-8'), str(_root_conf), 'exec'), _shared)
globals().update({k: v for k, v in _shared.items() if not k.startswith('_')})

language = 'en'

# CNAME と .nojekyll はサイトの最上位（日本語版の出力）にだけ要る。githubpages 拡張は
# html_baseurl が無いと出力先の CNAME を消す実装なので、英語版には持ち込まない（CLAUDE.md §2）。
extensions = [e for e in extensions if e != 'sphinx.ext.githubpages']  # noqa: F821
html_extra_path = []

exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store', 'source/_generated']
templates_path = ['../_templates']
html_static_path = ['../_static']
html_favicon = '../source/images/favicon/Quloud_B.png'

html_context = {
    'lang_switch': {
        'caption': 'Language',
        'label': '日本語',
        'prefix': '',
        'up': 1,
        'hreflang': 'ja',
    },
}
