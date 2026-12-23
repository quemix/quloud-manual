# Quloud マニュアルのビルド
#
# BUILDDIR は _build/html。docs/ は GitHub Pages の公開物で、
# make publish のときだけ更新する。docs/ を直接のビルド先にすると、
# そこに置いた手作業のファイルがビルドのたびに失われる。

VENV        = .venv
PYTHON      = $(VENV)/bin/python
SPHINXBUILD = $(VENV)/bin/sphinx-build
SPHINXOPTS  ?=
SOURCEDIR   = .
BUILDDIR    = _build/html
PUBLISHDIR  = docs
EN_SOURCEDIR = en
EN_BUILDDIR  = $(BUILDDIR)/en
# 撮影する画面の言語（ja / en）。英語は en/source/images/v70/ と meta/images_*_en.csv。
SHOTS_LANG ?= ja

.PHONY: venv html strict dump generate checkgen check-en en-mark test release-notes release-notes-en \
        shots-install shots shots-ledger shots-check publish clean help claude-link

.DEFAULT_GOAL := help

venv:
	python3.13 -m venv $(VENV)
	$(VENV)/bin/pip install --upgrade pip
	$(VENV)/bin/pip install -r requirements.txt

# meta/claude/ にある CLAUDE.md と .claude/ の実体へシンボリックリンクを張る。
# 実体は非公開リポジトリ meta/ 側にあるため、meta/ を clone していない環境では
# リンク先が無く CLAUDE.md / .claude/ は使えない。
claude-link:
	@test -d meta/claude || { echo "meta/ が無い。先に meta を clone する（README 参照）"; exit 1; }
	@test ! -e .claude   -o -L .claude   || { echo ".claude が実ディレクトリとして存在する。退避してから実行する"; exit 1; }
	@test ! -e CLAUDE.md -o -L CLAUDE.md || { echo "CLAUDE.md が実ファイルとして存在する。退避してから実行する"; exit 1; }
	ln -sfn meta/claude/CLAUDE.md CLAUDE.md
	ln -sfn meta/claude/dotclaude .claude

html:
	@$(SPHINXBUILD) -b html "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS)
	@$(SPHINXBUILD) -b html "$(EN_SOURCEDIR)" "$(EN_BUILDDIR)" $(SPHINXOPTS)

# 警告をエラーとして扱う。章の完了判定に使う。日本語版の後に英語版（en/ → _build/html/en）を作る。
strict:
	@$(SPHINXBUILD) -b html "$(SOURCEDIR)" "$(BUILDDIR)" -W $(SPHINXOPTS)
	@$(SPHINXBUILD) -b html "$(EN_SOURCEDIR)" "$(EN_BUILDDIR)" -W $(SPHINXOPTS)

# ~/v6.0 のマスタデータを meta/master_dump.json に落とす（rails コンテナが必要）
dump:
	tools/dump_master.sh

# dump から source/_generated/**.rst（日本語版）と en/source/_generated/*.rst（英語版）を生成する。
# 英語版は英語が欠けていると止まる（tools/table_texts.py の冒頭を参照）。
generate:
	$(PYTHON) tools/gen_master_tables.py
	$(PYTHON) tools/gen_master_tables.py --lang en

# source/_generated/ 配下の全ファイルが RST として読めるかを検査する。
# conf.py が source/_generated を toctree から外しているため、章から
# include されていないファイルは make strict では検査されない。
checkgen:
	tools/checkgen.sh source ja
	tools/checkgen.sh en/source en

# 英語版が日本語版と揃っているか（構造・反映漏れ）と、英語版の HTML に日本語が残っていないか。
# html の検査はビルド後の _build/html/en を見るので、先に make strict を流す。
# 日本語版だけを先に公開することがあるので、publish はこれで止めない（公開前の確認で流す）。
check-en:
	$(PYTHON) tools/check_en.py check
	$(PYTHON) tools/check_en.py html

# 英語版の章を訳した・直した後に、その時点の日本語版のハッシュを台帳に記録する。
#   make en-mark CH="index calculation"
en-mark:
	@test -n "$(CH)" || { echo 'CH="<章> ..." を指定する'; exit 1; }
	$(PYTHON) tools/check_en.py mark $(CH)

test:
	$(PYTHON) -m unittest discover -s tools/tests -t . -v

# 判定済みの候補一覧（meta/changelog_candidates.csv, meta/changelog_manual_entries.csv）
# から source/_generated/release_notes_v70*.rst（日本語版。Ver.7.0・7.0.1・7.0.2・7.0.3）を
# 生成し、続けて release-notes-en で英語版（en/source/_generated/）も生成する。
# どの版に載せるかは CSV の `版` 列（空欄は 7.0）。
# generate とは入力が違う（master_dump.json ではなく triage の CSV）ので分けている。
release-notes:
	$(PYTHON) tools/gen_release_notes_v70.py --version 7.0
	$(PYTHON) tools/gen_release_notes_v70.py --version 7.0.1
	$(PYTHON) tools/gen_release_notes_v70.py --version 7.0.2
	$(PYTHON) tools/gen_release_notes_v70.py --version 7.0.3
	$(PYTHON) tools/gen_release_notes_v70.py --version 7.0.4
	$(MAKE) release-notes-en

# Ver.7.0 以降の英語版。載せる行の 掲載文_en が空なら生成を止める。
release-notes-en:
	$(PYTHON) tools/gen_release_notes_v70.py --lang en --version 7.0
	$(PYTHON) tools/gen_release_notes_v70.py --lang en --version 7.0.1
	$(PYTHON) tools/gen_release_notes_v70.py --lang en --version 7.0.2
	$(PYTHON) tools/gen_release_notes_v70.py --lang en --version 7.0.3
	$(PYTHON) tools/gen_release_notes_v70.py --lang en --version 7.0.4

# 画面キャプチャ。撮影対象はローカル Docker の Nuxt（http://localhost:3000）で、
# 保存先は source/images/v70/。撮影直前に meta/shots_redactions.json で識別情報を
# 置換し、置換漏れがあれば撮影を失敗させる（素の画面が公開物に混ざらないようにする）。
#
#   QULOUD_SHOTS_EMAIL=... QULOUD_SHOTS_PASSWORD=... make shots
#
# 資格情報は非公開リポジトリ meta/ の README を参照。ここに既定値は置かない。
shots-install:
	cd shots && npm install

shots: shots-install
	cd shots && QULOUD_SHOTS_LANG=$(SHOTS_LANG) npx playwright test $(SHOTSOPTS)
	$(MAKE) shots-ledger SHOTS_LANG=$(SHOTS_LANG)
	$(MAKE) shots-check

# 撮影記録を指定言語の画像台帳に取り込む（既定は shots/.out/*.json → meta/images_assets.csv）。
shots-ledger:
	$(PYTHON) tools/shots_ledger.py build --lang $(SHOTS_LANG)

# 画像・画像台帳・掲載箇所台帳の整合を、日本語版と英語版の両方で検査する。
shots-check:
	$(PYTHON) tools/shots_ledger.py check --lang ja
	$(PYTHON) tools/shots_ledger.py check --lang en

# 公開物を更新する。
#
# 必ず clean してから strict ビルドする。sphinx.ext.githubpages は
# html_baseurl が未設定のとき出力先の CNAME を削除する実装で
# (sphinx/ext/githubpages.py の create_nojekyll_and_cname)、CNAME を
# 戻すのは html_extra_path のコピーだけ。ソース無変更の再ビルドでは
# 戻らないので、増分ビルドの結果を rsync --delete で反映すると
# docs/CNAME が消えて独自ドメインが落ちる。
publish:
	$(MAKE) clean
	$(MAKE) strict
	rsync -a --delete "$(BUILDDIR)/" "$(PUBLISHDIR)/"

clean:
	rm -rf "$(BUILDDIR)"

help:
	@echo "venv          : .venv を作り requirements.txt を導入する"
	@echo "claude-link   : CLAUDE.md / .claude/ を meta/claude/ へのシンボリックリンクとして張る"
	@echo "html          : _build/html（日本語版）と _build/html/en（英語版）にビルドする"
	@echo "strict        : 日本語版と英語版（en/）を警告エラーでビルドする"
	@echo "dump          : ~/v6.0 のマスタデータを meta/master_dump.json に落とす"
	@echo "generate      : dump から source/_generated/**.rst と en/source/_generated/*.rst を生成する"
	@echo "checkgen      : source/_generated/ と en/source/_generated/ 配下の全ファイルが RST として読めるか検査する"
	@echo "check-en      : 日英の原稿の同期とビルド済みの英語版 HTML を検査する"
	@echo 'en-mark       : CH="<章> ..." の翻訳時点の日本語版のハッシュを台帳に記録する'
	@echo "test          : tools/ のテストを走らせる"
	@echo "release-notes : 判定済みの候補一覧から日本語版・英語版の変更履歴を生成する"
	@echo "release-notes-en : 判定済みの候補一覧から英語版の変更履歴を生成する"
	@echo "shots         : 画面キャプチャを撮り直し、台帳を更新して検査する"
	@echo "shots-ledger  : 撮影記録を指定言語の画像台帳に取り込む（SHOTS_LANG=ja または en）"
	@echo "shots-check   : 画像と台帳の整合を検査する"
	@echo "publish       : clean してから strict ビルドし、結果を docs/ に反映する"
	@echo "clean         : _build/html を消す"
