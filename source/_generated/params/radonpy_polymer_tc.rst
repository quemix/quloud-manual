.. これは tools/gen_master_tables.py が生成したファイルです。手で編集しないでください。
.. 生成元コミット: 9fecad1b473b6e34bf4c9dcbda4b1616157be2f9 (dev_v701_ji)
.. マスタ取得日時（dump 実行）: 2026-10-06T04:46:53Z
.. マスタ同期日時: 2026-10-02T09:25:04Z
.. 再生成: make dump && make generate

~~~~~~~~~~~~~~
装置パラメータ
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
   * - NEMD ステップ数
     - ``radonpy_tc_nemd_steps``
     - 整数
     - -
     - ``5000000``
     - 100000 以上、必須
     - -
     - -
   * - セル複製数（熱流方向）
     - ``radonpy_tc_n_replicate``
     - 整数
     - -
     - ``3``
     - 1 以上、必須
     - -
     - -
   * - 熱流方向
     - ``radonpy_tc_axis``
     - 選択
     - -
     - ``x``
     - 必須
     - X軸（``x``） / Y軸（``y``） / Z軸（``z``）
     - -

