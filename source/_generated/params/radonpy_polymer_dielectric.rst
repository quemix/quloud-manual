.. これは tools/gen_master_tables.py が生成したファイルです。手で編集しないでください。
.. 生成元コミット: a750e850e3e991a52bb7e761d56c048b9a826ec8 (dev_v702_ji)
.. マスタ取得日時（dump 実行）: 2026-11-04T04:19:28Z
.. マスタ同期日時: 2026-10-29T22:59:11Z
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
   * - 交流電場周波数
     - ``radonpy_dielectric_freq``
     - 数値（指数表記）
     - Hz
     - ``1000000000.0``
     - 1.0 以上、必須
     - -
     - -
   * - 電場振幅
     - ``radonpy_dielectric_amplitude``
     - 数値
     - V/Å
     - ``0.01``
     - 0.0001 以上、必須
     - -
     - -

