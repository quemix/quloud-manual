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
   * - 最適化最大ステップ数
     - ``opt_max_steps``
     - 整数
     - -
     - ``1000``
     - 1 以上 2000 以下、必須
     - -
     - -
   * - 力の収束閾値
     - ``opt_force_convergence``
     - 数値
     - kJ/mol/nm
     - ``100.0``
     - 0.001 以上、必須
     - -
     - -
   * - 初期ステップ幅
     - ``gromacs_emstep``
     - 数値
     - nm
     - ``0.01``
     - 0.0001 以上
     - -
     - -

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
   * - 積分器（最小化アルゴリズム）
     - ``gromacs_integrator``
     - 選択
     - -
     - ``steep``
     - 必須
     - 最急降下法（steep）（``steep``） / 共役勾配法（cg）（``cg``） / L-BFGS（``l-bfgs``）
     - -

