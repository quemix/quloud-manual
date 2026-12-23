/**
 * 撮影スペックが要素を掴むのに使う画面の文言（日英）。
 *
 * 英語は Ver.7.0.3 のアプリの英語ロケールの、同じキーの文字列（キー名はロケールのキー）。
 * master.* はマスタ（capabilities.name_en、結果カードの result_group_label_en）。
 * applicant.* は利用申込の画面で、文言が直書きの日本語なので英語にならない（ja と同じ値）。
 * アプリの文言が変わったら、ここを直す。
 */
import { SHOT_LANG } from './locale'

const LABELS = {
  'common.filterToolbar.filter': { ja: 'フィルター', en: 'Filter' },
  'project.create.trigger': { ja: '新規プロジェクト', en: 'New Project' },
  'dashboard.tabs.projects': { ja: 'プロジェクト', en: 'Projects' },
  'dashboard.tabs.materials': { ja: 'マテリアル', en: 'Materials' },
  'dashboard.tabs.jobs': { ja: 'ジョブ', en: 'Jobs' },
  'dashboard.tabs.properties': { ja: 'プロパティ', en: 'Properties' },
  'layout.navigation.account': { ja: 'アカウント', en: 'Account' },
  'layout.account.signOut': { ja: 'サインアウト', en: 'Sign Out' },
  'layout.navigation.help': { ja: 'ヘルプ', en: 'Help' },
  'layout.navigation.settings': { ja: '設定', en: 'Settings' },
  'layout.navigation.information': { ja: '利用情報', en: 'Usage information' },
  'material.create.trigger': { ja: '新規マテリアル', en: 'New Material' },
  'material.crystalSearch.trigger': { ja: 'Crystal DBで検索', en: 'Search in Crystal DB' },
  'material.moleculeSearch.trigger': { ja: 'Molecule DBで検索', en: 'Search in Molecule DB' },
  'material.moleculeSearch.menu.pubchem': { ja: 'PubChemで検索', en: 'Search in PubChem' },
  'material.moleculeSearch.menu.polymerPreset': { ja: 'ポリマープリセットから選択', en: 'Select from Polymer Presets' },
  'material.fileUpload.trigger': { ja: 'ファイルアップロード', en: 'File Upload' },
  'modeler.supercell.title': { ja: 'スーパーセル', en: 'Supercell' },
  'modeler.surface.title': { ja: '表面', en: 'Surface' },
  'job.create.trigger': { ja: 'ジョブ作成', en: 'Create Job' },
  'job.create.selection.open': { ja: '開く', en: 'Open' },
  'job.parameters.groups.instrument': { ja: '装置パラメータ', en: 'Instrument Parameters' },
  'job.run.openAdvanced': { ja: '詳細設定を開く', en: 'Open Advanced Settings' },
  // HPC タブのノード数の選択肢。「<数> <job.run.hpcTab.nodesSuffixPlural>」
  'job.run.hpcTab.twoNodes': { ja: '2 ノード', en: '2 nodes' },
  'job.parsedResults.menuAddToProperty': { ja: 'Propertyに登録', en: 'Add to Property' },
  'job.resultKeys.psi4_freq_modes.modes': { ja: '振動モード', en: 'Vibrational modes' },
  'master.capability.bands': { ja: '電子バンド構造', en: 'Electronic Band Structure' },
  'master.capability.effective_mass': { ja: '有効質量', en: 'Effective Mass' },
  'master.capability.electrostatic_potential': { ja: '静電ポテンシャル', en: 'Electrostatic Potential' },
  'master.resultGroup.effective_mass': { ja: '有効質量', en: 'Effective Mass' },
  'master.resultGroup.electrostatic_potential': {
    ja: '静電ポテンシャル（平面平均）', en: 'Electrostatic Potential (Planar Average)',
  },
  'master.resultGroup.md_timeseries': { ja: '時間発展データ（MD）', en: 'Time Evolution Data (MD)' },
  'master.property.smearing_contribution': { ja: 'スメアリングの寄与（−TS）', en: 'Smearing contribution (−TS)' },
  'applicant.agree': { ja: '同意する', en: '同意する' },
  'applicant.confirm': { ja: '確認', en: '確認' },
  'applicant.submit': { ja: '申込', en: '申込' },
} as const

export type LabelKey = keyof typeof LABELS

export function L(key: LabelKey): string {
  return LABELS[key][SHOT_LANG]
}

/** 「ジョブ作成」の Step のタブ（job.create.form.step）。 */
export function stepTab(n: number): RegExp {
  return SHOT_LANG === 'ja' ? new RegExp(`ステップ ${n}`) : new RegExp(`Step ${n}`)
}
