// 9 章「計算 Job の登録」。
//
// 題材は「サンプルプロジェクト」の結晶マテリアル Si2 に対する
// Quantum ESPRESSO の「電子バンド構造」（3 ステップ）。
//
// **「作成」は押さない。** 押すと開発 DB に Job が残る。ダイアログとフォームの
// 見た目だけを撮る。
import { defineShots, settle } from '../../lib/shot'
import { L, stepTab } from '../../lib/labels'
import type { Page } from '@playwright/test'

const SI2 = 'mt-63f38596-e00b-418c-b64a-cb70c637c281'

/** 「ハンズオンセミナー」の結晶 Si（静電ポテンシャルの候補になる QE の SCF・構造最適化の Job がある）。 */
const SI_SEMINAR = 'mt-eb863c9d-5e58-4178-bdb8-ac87f3edd2e0'

const openSelection = async (page: Page, material: string = SI2) => {
  await page.goto(`/materials/${material}`)
  await settle(page, 1500)
  await page.getByRole('button', { name: L('job.create.trigger') }).first().click()
  await page.getByRole('dialog').waitFor()
  await settle(page, 800)
}

const openForm = async (page: Page) => {
  await openSelection(page)
  await page.getByText('Quantum ESPRESSO', { exact: true }).first().click()
  await settle(page, 400)
  await page.getByText(L('master.capability.bands'), { exact: true }).first().click()
  await settle(page, 400)
  await page.getByRole('button', { name: L('job.create.selection.open'), exact: true }).click()
  await settle(page, 1500)
}

defineShots([
  {
    name: 'calculation_selection_initial',
    chapter: 'calculation',
    feature: '計算ソフト／計算機能の選択',
    state: '初期表示',
    expectUrl: /\/materials\//,
    skipIf: () => '章に掲載しない（Ver.7.0.3 では初期表示に DFT-1/2 が写る）ので撮らない',
    prepare: openSelection,
  },
  {
    name: 'calculation_selection_chosen',
    chapter: 'calculation',
    feature: '計算ソフト／計算機能の選択',
    state: '計算ソフトと計算機能を選んだ状態',
    expectUrl: /\/materials\//,
    prepare: async (page) => {
      await openSelection(page)
      await page.getByText('Quantum ESPRESSO', { exact: true }).first().click()
      await settle(page, 400)
      await page.getByText(L('master.capability.bands'), { exact: true }).first().click()
      await settle(page, 600)
    },
  },
  {
    name: 'calculation_form_step1',
    chapter: 'calculation',
    feature: 'ジョブ作成フォーム',
    state: 'ステップ 1（SCF）',
    expectUrl: /\/materials\//,
    // fullPage は効かない。ダイアログが固定高で内側にスクロールを持つので、
    // ページを伸ばしてもダイアログの中身は切れたままになる。
    // 続きは calculation_form_groups で撮る。
    prepare: openForm,
  },
  {
    name: 'calculation_form_groups',
    chapter: 'calculation',
    feature: 'ジョブ作成フォーム',
    state: '実験パラメータ・装置パラメータ',
    expectUrl: /\/materials\//,
    prepare: async (page) => {
      await openForm(page)
      // ダイアログの中身をスクロールして、物理モデルより下のまとまりを出す。
      await page.getByText(L('job.parameters.groups.instrument'), { exact: true }).scrollIntoViewIfNeeded()
      await settle(page, 500)
    },
  },
  {
    name: 'calculation_form_step3',
    chapter: 'calculation',
    feature: 'ジョブ作成フォーム',
    state: 'ステップ 3（電子バンド構造）',
    expectUrl: /\/materials\//,
    prepare: async (page) => {
      await openForm(page)
      await page.getByRole('tab', { name: stepTab(3) }).click()
      await settle(page, 800)
    },
  },
  {
    name: 'calculation_select_band_job',
    chapter: 'calculation',
    feature: 'ジョブ作成フォーム',
    state: '有効質量の Step 1「バンド計算結果選択」',
    expectUrl: /\/materials\//,
    prepare: async (page) => {
      await openSelection(page)
      await page.getByText('Quantum ESPRESSO', { exact: true }).first().click()
      await settle(page, 400)
      await page.getByText(L('master.capability.effective_mass'), { exact: true }).first().click()
      await settle(page, 400)
      await page.getByRole('button', { name: L('job.create.selection.open'), exact: true }).click()
      await settle(page, 2000)
    },
  },
  {
    name: 'calculation_select_scf_job',
    chapter: 'calculation',
    feature: 'ジョブ作成フォーム',
    state: '静電ポテンシャルの Step 1「SCF結果選択」',
    expectUrl: /\/materials\//,
    prepare: async (page) => {
      await openSelection(page, SI_SEMINAR)
      await page.getByText('Quantum ESPRESSO', { exact: true }).first().click()
      await settle(page, 400)
      await page.getByText(L('master.capability.electrostatic_potential'), { exact: true }).first().click()
      await settle(page, 400)
      await page.getByRole('button', { name: L('job.create.selection.open'), exact: true }).click()
      await settle(page, 2000)
    },
  },
])
