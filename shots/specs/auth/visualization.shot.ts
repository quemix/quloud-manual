// 12 章「計算結果の可視化」。
//
// 題材は 9・10 章と同じ Si2 × Quantum ESPRESSO「電子バンド構造」の実行済み Job
// （v7spec-qebands-si2 / 表示名 Si2-bands-02、Status: Succeeded）。
//
// **「結果を解析」は押さない。** 押すと ParsedResult を作り直して開発 DB を
// 書き換える。既にある解析済みの結果を撮る。
// Ver.7.0.4 で増えた項目（SCF のスメアリングの寄与、GROMACS の圧力・体積・密度）は、
// 開発 DB とファイルの写しを使う環境で解析し直してから撮った。解析し直していない DB では
// 項目が無く、撮影は失敗する（古い表示を黙って撮らないため）。
import { defineShots, settle } from '../../lib/shot'
import { L, stepTab } from '../../lib/labels'
import type { Page } from '@playwright/test'

const SI2 = 'mt-63f38596-e00b-418c-b64a-cb70c637c281'
const QID_SUCCEEDED = '7f6bdb5a-b051-4035-9fb2-547e23e60c42'
/** Si2-bands-06（電子バンド構造。k 点の経路は「構造から高対称点経路を取得」・succeeded）。Ver.7.0.3 のローカル開発環境で 2026-12-01 に撮影用に実行した Job。
 *  高対称点ラベルの修正後に解析したので、バンド図のラベルが正しく出る。 */
const QID_BAND_V703 = 'cbec5262-cc8a-4f01-ac9a-c68e48578097'
/** v7spec-qelat-normal-si2（格子定数最適化・succeeded / 表示名 Si2-latopt-01）。
 *  構造のカード（3D ビューア）と「Materialとして保存」を撮るために使う。 */
const QID_LATTICE_OPT = '4365d281-7caf-4ca2-8f14-4782d158e96d'

const openResults = async (page: Page, qid: string = QID_SUCCEEDED) => {
  await page.goto(`/materials/${SI2}?m=job&qid=${qid}`)
  await settle(page, 2000)
  // 「Results」の節へ送る。左のナビと同じ scrollTo（job/item.vue の 72 px オフセット）。
  await page.locator('#section-results-summary').waitFor()
  await page.evaluate(() => {
    const el = document.getElementById('section-results-summary')
    if (!el) return
    window.scrollTo({ top: el.getBoundingClientRect().top + window.scrollY - 72 })
  })
  await settle(page, 900)
}

/** Si2-effmass-04（有効質量・succeeded）。親は Si2-bands-06。Ver.7.0.3 のローカル開発環境で 2026-12-01 に撮影用に実行した Job
 *  （親が高対称点ラベルの修正後のバンド計算なので、重ね描きのラベルも正しく出る）。 */
const QID_EFFMASS = '41104380-3ca1-4eff-a6d9-85f64a11f0ef'
/** 「ハンズオンセミナー」の結晶 Si と、その静電ポテンシャルの Job（qepp-e2e-si-pp / 表示名 Si-potential-01）。 */
const SI_SEMINAR = 'mt-eb863c9d-5e58-4178-bdb8-ac87f3edd2e0'
const QID_POTENTIAL = '02856433-b47f-43f4-91d8-3014b4bbc234'

/** 古典 MD（GROMACS・NPT・1000 ステップ・succeeded）。 */
const GMX_MATERIAL = 'mt-a2914ae9-e774-4996-9a15-0d05b7957653'
const QID_GMX_NPT = 'e8d84b05-d045-47f8-89c9-479f44026698'
const MD_CARD = `.v-card--variant-outlined:has(> .text-subtitle-2:text-is("${L('master.resultGroup.md_timeseries')}"))`

const openResultsOf = async (page: Page, material: string, qid: string) => {
  await page.goto(`/materials/${material}?m=job&qid=${qid}`)
  await settle(page, 2000)
  await page.locator('#section-results-summary').waitFor()
  await page.evaluate(() => {
    const el = document.getElementById('section-results-summary')
    if (!el) return
    window.scrollTo({ top: el.getBoundingClientRect().top + window.scrollY - 72 })
  })
  await settle(page, 1500)
}

defineShots([
  {
    name: 'visualization_results_step1',
    chapter: 'visualization',
    feature: '計算結果（Results）',
    state: 'ステップ 1（SCF）のカード',
    expectUrl: /\/materials\/.*m=job/,
    prepare: async (page) => {
      await openResults(page)
      await page.locator('#section-results-summary')
        .getByText(L('master.property.smearing_contribution')).waitFor({ timeout: 10_000 })
    },
  },
  {
    name: 'visualization_results_band',
    chapter: 'visualization',
    feature: '計算結果（Results）',
    state: 'ステップ 3（電子バンド構造）のバンド図',
    expectUrl: /\/materials\/.*m=job/,
    prepare: async (page) => {
      await openResults(page, QID_BAND_V703)
      // 「入力」の節にも同じステップタブがあるので、Results の節に限定する。
      await page.locator('#section-results-summary')
        .getByRole('tab', { name: stepTab(3) }).click()
      await settle(page, 2500)
      await page.locator('#section-results-summary').evaluate((el) => {
        window.scrollTo({ top: el.getBoundingClientRect().top + window.scrollY - 72 })
      })
      await settle(page, 800)
    },
  },
  {
    name: 'visualization_card_menu',
    chapter: 'visualization',
    feature: '結果カードのメニュー',
    state: 'Property に登録・削除',
    expectUrl: /\/materials\/.*m=job/,
    prepare: async (page) => {
      await openResults(page)
      await page.locator('.v-sheet .position-relative').first()
        .locator('button:has(.mdi-dots-vertical)').click()
      await settle(page, 600)
    },
  },
  {
    name: 'visualization_results_structure',
    chapter: 'visualization',
    feature: '計算結果（Results）',
    state: '構造のカード（格子定数最適化）',
    expectUrl: /\/materials\/.*m=job/,
    prepare: (page) => openResults(page, QID_LATTICE_OPT),
  },
  {
    name: 'visualization_results_effmass',
    chapter: 'visualization',
    feature: '計算結果（Results）',
    state: '有効質量のカード（表とバンド図）',
    expectUrl: /\/materials\/.*m=job/,
    // カードだけを切り出す（ヘッダーの版数表示や左のナビの Job 名を写さない）。
    clip: `.v-card--variant-outlined:has(> .text-subtitle-2:text-is("${L('master.resultGroup.effective_mass')}"))`,
    prepare: async (page) => {
      await openResultsOf(page, SI2, QID_EFFMASS)
      // カードが画面より縦に長いので、切り出すときに上部の固定のアプリバーが重なる。隠してから撮る。
      await page.addStyleTag({ content: '.v-app-bar, header.v-toolbar { visibility: hidden !important; }' })
      await settle(page, 300)
    },
  },
  {
    name: 'visualization_results_potential',
    chapter: 'visualization',
    feature: '計算結果（Results）',
    state: '静電ポテンシャル（平面平均）のカード',
    expectUrl: /\/materials\/.*m=job/,
    clip: `.v-card--variant-outlined:has(> .text-subtitle-2:text-is("${L('master.resultGroup.electrostatic_potential')}"))`,
    prepare: (page) => openResultsOf(page, SI_SEMINAR, QID_POTENTIAL),
  },
  {
    name: 'visualization_results_gromacs_md',
    chapter: 'visualization',
    feature: '計算結果（Results）',
    state: '時間発展データ（GROMACS の古典 MD・密度）',
    expectUrl: /\/materials\/.*m=job/,
    // カードだけを切り出す（ジョブ名とヘッダーを写さない）。
    clip: MD_CARD,
    prepare: async (page) => {
      await openResultsOf(page, GMX_MATERIAL, QID_GMX_NPT)
      const card = page.locator(MD_CARD)
      await card.locator('.v-select').click()
      await page.getByRole('option', { name: 'Density', exact: true }).click()
      // グラフは iframe で、量を切り替えると読み込み直す。描き終わる前に撮ると空白になる。
      await card.frameLocator('iframe').getByText('Density (g/cm^3)').waitFor({ timeout: 30_000 })
      await page.addStyleTag({ content: '.v-app-bar, header.v-toolbar { visibility: hidden !important; }' })
      await page.evaluate(() => (document.activeElement as HTMLElement | null)?.blur())
      await settle(page, 800)
    },
  },
])
