.. これは tools/gen_master_tables.py が生成したファイルです。手で編集しないでください。
.. 生成元コミット: a750e850e3e991a52bb7e761d56c048b9a826ec8 (dev_v702_ji)
.. マスタ取得日時（dump 実行）: 2026-11-04T04:19:28Z
.. マスタ同期日時: 2026-10-29T22:59:11Z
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
   * - スピン多重度
     - ``spin``
     - 整数
     - -
     - ``1``
     - 1 以上、必須
     - 非磁性（``wospin``） / コリニア磁性（``collinear``） / ノンコリニア磁性（``noncollinear``）
     - -
   * - Reference
     - ``reference``
     - 選択
     - -
     - ``RHF``
     - 必須
     - RHF（制限付き、閉殻専用）（``RHF``） / UHF（非制限）（``UHF``） / ROHF（制限付き開殻）（``ROHF``）
     - -
   * - 荷電状態
     - ``charge_state``
     - 整数
     - e
     - ``0``
     - -
     - -
     - -
   * - 計算手法
     - ``exchange_correlation``
     - 選択
     - -
     - ``b3lyp``
     - 必須
     - HF（``hf``） / B3LYP（``b3lyp``） / PBE（``pbe``） / M06-2X（``m06-2x``） / ωB97X-D3BJ（``wb97x-d3bj``） / CAM-B3LYP（``cam-b3lyp``） / MP2（``mp2``）
     - -
   * - 基底関数系
     - ``basis_set``
     - 選択
     - -
     - ``6-31G(d,p)``
     - 必須
     - STO-3G（最小基底、高速・低精度）（``STO-3G``） / 3-21G（``3-21G``） / 6-31G(d,p)（標準）（``6-31G(d,p)``） / 6-311G(d,p)（``6-311G(d,p)``） / cc-pVDZ（``cc-pVDZ``） / cc-pVTZ（高精度）（``cc-pVTZ``） / aug-cc-pVDZ（拡散関数付き）（``aug-cc-pVDZ``）
     - -
   * - ファンデルワールス補正
     - ``vdw``
     - 有効・無効
     - -
     - 無効
     - -
     - -
     - ``!['wb97x-d3bj', 'mp2'].includes(params.exchange_correlation)``
   * - 分散補正種別
     - ``psi4_dispersion_type``
     - 選択
     - -
     - ``d3bj``
     - -
     - D3(BJ)（推奨）（``d3bj``） / D3(zero)（``d3zero``） / D2（``d2``） / NL（非局所）（``nl``）
     - ``params.vdw === true && !['wb97x-d3bj', 'mp2'].includes(params.exchange_correlation)``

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
   * - 収束閾値 (G\_CONVERGENCE)
     - ``psi4_g_convergence``
     - 選択
     - -
     - ``QCHEM``
     - 必須
     - QCHEM（デフォルト）（``QCHEM``） / GAU（``GAU``） / GAU\_LOOSE（緩い）（``GAU_LOOSE``） / GAU\_TIGHT（厳しい）（``GAU_TIGHT``） / GAU\_VERYTIGHT（非常に厳しい）（``GAU_VERYTIGHT``） / TURBOMOLE（``TURBOMOLE``） / CFOUR（``CFOUR``） / MOLPRO（``MOLPRO``） / NWCHEM\_LOOSE（緩い）（``NWCHEM_LOOSE``） / INTERFRAG\_TIGHT（分子間、厳しい）（``INTERFRAG_TIGHT``）
     - -
   * - 最大反復回数 (GEOM\_MAXITER)
     - ``psi4_geom_maxiter``
     - 整数
     - -
     - ``50``
     - 1 以上 1000 以下、必須
     - -
     - -

