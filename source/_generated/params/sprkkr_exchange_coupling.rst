.. これは tools/gen_master_tables.py が生成したファイルです。手で編集しないでください。
.. 生成元コミット: 9fecad1b473b6e34bf4c9dcbda4b1616157be2f9 (dev_v701_ji)
.. マスタ取得日時（dump 実行）: 2026-10-06T04:46:53Z
.. マスタ同期日時: 2026-10-02T09:25:04Z
.. 再生成: make dump && make generate

~~~~~~~~~~~~~~
実験パラメータ
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - 項目名
     - キー
     - 型
     - 単位
     - 既定値
     - 範囲・制約
     - 選択肢
     - 表示条件
   * - 計算モード (MODE)
     - ``sprkkr_mode``
     - 選択
     - -
     - ``SP-SREL``
     - -
     - SP-SREL (スカラー相対論的)（``SP-SREL``） / FREL (完全相対論的)（``FREL``）
     - -
   * - k点数 (NKTAB)
     - ``sprkkr_nktab``
     - 整数
     - -
     - ``300``
     - -
     - -
     - -
   * - エネルギーメッシュ数 (NE)
     - ``sprkkr_ne``
     - 整数
     - -
     - ``32``
     - -
     - -
     - -
   * - エネルギー最小値 (EMIN)
     - ``sprkkr_emin``
     - 数値
     - -
     - ``-0.2``
     - -
     - -
     - -
   * - クラスター半径 (CLURAD)
     - ``sprkkr_clurad``
     - 整数
     - -
     - ``2``
     - 1 以上、必須
     - -
     - -
   * - 全サイトの結合を出力する（結合ごとの Mag MC 用、FREL のみ）
     - ``sprkkr_jxc_all_sites``
     - 選択
     - -
     - ``0``
     - -
     - しない（``0``） / する（``1``）
     - 「計算モード (MODE)」が「FREL (完全相対論的)」のとき

