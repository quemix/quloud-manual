.. これは tools/gen_master_tables.py が生成したファイルです。手で編集しないでください。
.. 生成元コミット: 9fecad1b473b6e34bf4c9dcbda4b1616157be2f9 (dev_v701_ji)
.. マスタ取得日時（dump 実行）: 2026-10-06T04:46:53Z
.. マスタ同期日時: 2026-10-02T09:25:04Z
.. 再生成: make dump && make generate

~~~~~~~~~~
物理モデル
~~~~~~~~~~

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
   * - 周期境界条件
     - ``pbc``
     - 選択
     - -
     - ``xyz``
     - 必須
     - xyz（全方向周期）（``xyz``） / xy（z方向非周期）（``xy``） / no（非周期）（``False``）
     - -
   * - 水モデル
     - ``water_model``
     - 選択
     - -
     - ``tip3p``
     - -
     - TIP3P（``tip3p``） / SPC/E（``spce``） / SPC（``spc``） / TIP4P-Ew（``tip4pew``） / OPC（``opc``） / OPC3（``opc3``）
     - -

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
   * - タイムステップ
     - ``timestep``
     - 数値
     - fs
     - ``1.0``
     - 0.001 以上 100.0 以下、必須
     - -
     - -
   * - ステップ数
     - ``num_steps``
     - 整数
     - -
     - ``10000``
     - 1 以上、必須
     - -
     - -
   * - 温度
     - ``temperature``
     - 数値
     - K
     - ``300.0``
     - 0.0 以上、必須
     - -
     - -
   * - アンサンブル
     - ``ensemble``
     - 選択
     - -
     - ``NVT``
     - 必須
     - NVE（ミクロカノニカル）（``NVE``） / NVT（カノニカル）（``NVT``） / NPT（等温等圧）（``NPT``）
     - -
   * - 圧力（NPT のみ）
     - ``pressure``
     - 数値
     - GPa
     - ``0.0``
     - -
     - -
     - 「アンサンブル」が「NPT（等温等圧）」のとき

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
   * - 温度制御アルゴリズム
     - ``thermostat``
     - 選択
     - -
     - ``V-rescale``
     - 必須
     - V-rescale（推奨）（``V-rescale``） / Nosé-Hoover（``Nose-Hoover``）
     - -
   * - 温度緩和時間
     - ``gromacs_tau_t``
     - 数値
     - ps
     - ``1.0``
     - 0.001 以上、必須
     - -
     - -
   * - 出力間隔
     - ``gromacs_output_freq``
     - 整数
     - steps
     - ``100``
     - 1 以上、必須
     - -
     - -

