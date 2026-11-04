#!/usr/bin/env bash
# ~/v6.0 のマスタデータを meta/master_dump.json に落とす。
#
# 前提: ~/v6.0 で docker compose の rails / db が起動していること。
#   cd ~/v6.0 && docker compose ps
#
# 本番と同じ版のマスタを取るときは、その版の worktree と別スタックを指す。
# メインの ~/v6.0 は次期版（v7.1 など）の作業ツリーで、payload builder の置き場所も
# マスタも本番と違う（2026-11-04、v7.0.2 対応で踏んだ）。v7.0.x 用の別スタック（v70x）の例:
#   W=~/v6.0/.worktrees/<v7.0.x の作業ブランチ>
#   QULOUD_CODE_DIR=$W \
#   QULOUD_COMPOSE="docker compose -p v70x -f docker-compose.yml -f $HOME/v6.0/docker-compose.second-stack.yml" \
#   QULOUD_MAIN_ROOT=$HOME/v6.0 make dump
#
# 注意（鮮度）: この dump はコンテナの DB を読むだけで、~/v6.0 の git コミットは
# 見ていない（source_commit / source_branch はあくまで「このホストの ~/v6.0 の
# チェックアウトが何だったか」の記録）。マスタデータの YAML を編集しても
# rake quloud:sync_master_data を流して DB に反映しない限り、dump の中身は
# 古いままになる。その場合、新しいコミット SHA に古いマスタが紐づいて記録される
# ことになるので、出力の master_synced_at と source_commit の対応がおかしくないか
# 確認すること。
#
# sync はこのスクリプトからも手でも流さない。~/v6.0 は他人の作業環境で、開発 DB は
# 読み取り専用として扱う（CLAUDE.md §6）。dump が古いと分かったら担当者へ依頼する。
set -euo pipefail

MANUAL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CODE_DIR="${QULOUD_CODE_DIR:-$HOME/v6.0}"
COMPOSE="${QULOUD_COMPOSE:-docker compose}"
OUT="$MANUAL_DIR/meta/master_dump.json"
RUNNER_TMP="$CODE_DIR/rails/tmp_dump_master.rb"
JSON_TMP="$CODE_DIR/rails/tmp_master_dump.json"

cleanup() { rm -f "$RUNNER_TMP" "$JSON_TMP"; }
trap cleanup EXIT

echo "code dir : $CODE_DIR"
echo "compose  : $COMPOSE"
cp "$MANUAL_DIR/tools/dump_master.rb" "$RUNNER_TMP"

echo "注意: dump はコンテナの DB から取る。マスタ YAML が変わっているのに sync"
echo "      (rake quloud:sync_master_data) が流れていないと、古いマスタが新しい"
echo "      コミット SHA で記録される。出力の master_synced_at で判別できる。"
echo "      sync はこちらから流さない（開発 DB は読み取り専用）。必要なら担当者へ依頼する。"

( cd "$CODE_DIR" && $COMPOSE exec -T -e RAILS_ENV=development rails \
    bundle exec rails runner /app/tmp_dump_master.rb )

test -f "$JSON_TMP" || { echo "dump が生成されなかった" >&2; exit 1; }

COMMIT="$(git -C "$CODE_DIR" rev-parse HEAD)"
BRANCH="$(git -C "$CODE_DIR" rev-parse --abbrev-ref HEAD)"

mkdir -p "$MANUAL_DIR/meta"
python3 - "$JSON_TMP" "$OUT" "$COMMIT" "$BRANCH" <<'PY'
import json, sys
src, dst, commit, branch = sys.argv[1:5]
with open(src, encoding="utf-8") as f:
    data = json.load(f)
merged = {"source_commit": commit, "source_branch": branch}
merged.update(data)
with open(dst, "w", encoding="utf-8") as f:
    json.dump(merged, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(f"wrote {dst}  ec={len(merged['engine_capabilities'])}  commit={commit[:8]} ({branch})  "
      f"master_synced_at={merged.get('master_synced_at')}")
PY
