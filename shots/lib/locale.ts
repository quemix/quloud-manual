/**
 * 撮影する画面の言語（QULOUD_SHOTS_LANG=ja|en、既定 ja）。
 *
 * 画面の言語の決まり方（Ver.7.0.3 のアプリで確認）：
 * - サインイン前：cookie quloud_locale（@nuxtjs/i18n の detectBrowserLanguage）
 * - サインイン後：認証のミドルウェアが GET /api/current_user の language_enum
 *   （DB のユーザー設定）で setLocale する。cookie だけでは英語にならない
 *
 * 開発 DB は書き換えない（CLAUDE.md §6）。英語で撮るときは current_user の応答だけを
 * ブラウザの中で書き換える。アプリは ssr: false なので、この API はすべてブラウザから
 * 呼ばれる。PATCH（プロフィールの保存）には触れない。
 */
import path from 'node:path'
import type { Page } from '@playwright/test'

export type ShotLang = 'ja' | 'en'

function readLang(): ShotLang {
  const raw = process.env.QULOUD_SHOTS_LANG ?? 'ja'
  if (raw !== 'ja' && raw !== 'en') {
    throw new Error(`QULOUD_SHOTS_LANG は ja か en にする: ${raw}`)
  }
  return raw
}

export const SHOT_LANG: ShotLang = readLang()

const REPO_DIR = path.resolve(__dirname, '..', '..')
export const IMAGE_DIR = SHOT_LANG === 'ja'
  ? path.join(REPO_DIR, 'source', 'images', 'v70')
  : path.join(REPO_DIR, 'en', 'source', 'images', 'v70')
export const OUT_DIR = SHOT_LANG === 'ja'
  ? path.join(REPO_DIR, 'shots', '.out')
  : path.join(REPO_DIR, 'shots', '.out', 'en')

export async function applyLocale(page: Page, baseURL: string): Promise<void> {
  await page.context().addCookies([{ name: 'quloud_locale', value: SHOT_LANG, url: baseURL }])
  if (SHOT_LANG === 'ja') return
  await page.route(/\/api\/current_user(?:\?|$)/, async (route) => {
    if (route.request().method() !== 'GET') return route.continue()
    const response = await route.fetch()
    const body = await response.json()
    if (body?.current_user) {
      body.current_user.language_enum = 'en'
    } else {
      console.warn('current_user の応答に current_user が無く、画面を英語に切り替えられなかった（日本語のまま撮れる）')
    }
    // 元の応答のヘッダをそのまま渡すと、書き換えた本文に古い content-length や
    // content-encoding（gzip など）が付いてしまう。本文を作り直すので外す。
    const headers = { ...response.headers() }
    delete headers['content-length']
    delete headers['content-encoding']
    await route.fulfill({ status: response.status(), headers, body: JSON.stringify(body) })
  })
}

const JAPANESE = /[぀-ヿ㐀-鿿！-｠][^\n]*/g

/**
 * 英語で撮るとき、撮影範囲に残っている日本語の行を集める（アプリ側の未翻訳）。
 * 撮影は止めない。撮影記録に書き、撮影後に一覧にしてユーザーに見せる。
 */
export async function japaneseIn(page: Page, clip?: string): Promise<string[]> {
  if (SHOT_LANG === 'ja') return []
  const text = await page.locator(clip ?? 'body').first()
    .evaluate((el) => (el as HTMLElement).innerText)
  return [...new Set((text.match(JAPANESE) ?? []).map((s) => s.trim()))]
}
