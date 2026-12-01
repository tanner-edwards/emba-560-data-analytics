import type { Phrases } from "@/lib/data"

// Tunable cutoffs (spec: phrase + badge, no number).
export const LOW_CHANCE = 0.33
export const HIGH_CHANCE = 0.6
export const BIG_WIN = 3
export const WIN = 1.25

export type Surprise = { key: string; label: string; tone: "good" | "bad" | "neutral"; phrase: string }

const LABELS: Record<string, [string, Surprise["tone"]]> = {
  "low|bigwin": ["Big surprise winner", "good"],
  "low|win": ["Surprise winner", "good"],
  "low|miss": ["As expected", "neutral"],
  "high|bigwin": ["Called it", "good"],
  "high|win": ["As expected", "good"],
  "high|miss": ["Big letdown", "bad"],
  "middle|win": ["Toss-up, won", "good"],
  "middle|bigwin": ["Toss-up, won big", "good"],
  "middle|miss": ["Toss-up, missed", "neutral"],
}

/** Stable per film (seeded by its id) so the phrase doesn't change on every render. */
export function surprise(phrases: Phrases, chance: number, multiple: number, seed: number | string): Surprise {
  const c = chance < LOW_CHANCE ? "low" : chance > HIGH_CHANCE ? "high" : "middle"
  const o = multiple >= BIG_WIN ? "bigwin" : multiple >= WIN ? "win" : "miss"
  const key = `${c}|${o}`
  const pool = phrases[key] ?? phrases[`${c}|win`] ?? ["—"]
  const h = [...String(seed)].reduce((a, ch) => (a * 31 + ch.charCodeAt(0)) >>> 0, 7)
  const [label, tone] = LABELS[key]
  return { key, label, tone, phrase: pool[h % pool.length] }
}
