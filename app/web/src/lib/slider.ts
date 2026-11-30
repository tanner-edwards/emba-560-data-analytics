import type { FlatInputs, FlatModel } from "@/model/flat"
import { scoreFlat } from "@/model/flat"

export type Scores = { p_worth: number; worth_lo: number; worth_hi: number; p_money: number; money_lo: number; money_hi: number }
export type Recipe = {
  primary_genre: string; mpaa_rating: string; budget_tier: string; runtime_band: string; release_month: number
  creative_type: string; source_group: string; sequel: number; distributor_group: string
  films: number; runtime_min: number; fin_budget: number; actual_money: number | null; actual_worth: number | null
  examples: { title: string; year: number; id: number | null }[]
  scores: Record<string, Scores>
}
export type SliderData = {
  worth_model: FlatModel; money_model: FlatModel
  fixed: FlatInputs; directors: Record<string, FlatInputs>
  recipes: Recipe[]; real_keys: (string | number | null)[][]
  options: Record<"primary_genre" | "mpaa_rating" | "creative_type" | "source_group" | "distributor_group", string[]>
}

/** What the user can set on the slider page. */
export type Mix = Pick<Recipe, "primary_genre" | "mpaa_rating" | "creative_type" | "source_group" | "distributor_group" | "sequel" | "runtime_min" | "fin_budget" | "release_month">

let cache: Promise<SliderData> | null = null
export const loadSlider = () =>
  (cache ??= fetch(`${import.meta.env.BASE_URL}data/slider.json`).then((r) => {
    if (!r.ok) throw new Error("Could not load slider.json")
    return r.json() as Promise<SliderData>
  }))

// Same bins as the notebook (§8/§10): budget pd.cut right-closed, runtime right-open.
export const budgetTier = (b: number) => (b <= 10e6 ? "under $10M" : b <= 30e6 ? "$10-30M" : b <= 80e6 ? "$30-80M" : "$80M+")
export const runtimeBand = (r: number) => (r < 95 ? "under 95" : r < 110 ? "95-109" : r < 125 ? "110-124" : "125+")

/** Both chances for a mix, scored the way the notebook's frame() does. */
export function scoreMix(d: SliderData, mix: Mix, director: string) {
  const x: FlatInputs = { ...d.fixed, ...d.directors[director], ...mix,
    log_budget: Math.log10(mix.fin_budget), major_producer: mix.distributor_group === "Major" ? 1 : 0 }
  return { worth: scoreFlat(d.worth_model, x), money: scoreFlat(d.money_model, x) }
}

/** How many real wide releases share all 5 recipe parts (genre, rating, budget tier, runtime band, month). */
export function backing(d: SliderData, mix: Mix) {
  const k = [mix.primary_genre, mix.mpaa_rating, budgetTier(mix.fin_budget), runtimeBand(mix.runtime_min), mix.release_month]
  return d.real_keys.filter((r) => r.every((v, i) => v === k[i])).length
}

export const mixOf = (r: Recipe): Mix => ({
  primary_genre: r.primary_genre, mpaa_rating: r.mpaa_rating, creative_type: r.creative_type, source_group: r.source_group,
  distributor_group: r.distributor_group, sequel: r.sequel, runtime_min: r.runtime_min, fin_budget: r.fin_budget, release_month: r.release_month,
})

export const sameMix = (a: Mix, b: Mix) => (Object.keys(a) as (keyof Mix)[]).every((k) => a[k] === b[k])

/** Lean: makes-money chance minus worth-seeing chance. Left = critics' pick, right = money-maker. */
export const lean = (s: { worth: number; money: number }) => s.money - s.worth

/** The best real recipe near a target lean: highest combined chance within ±0.05, else the nearest. */
export function pickRecipe(d: SliderData, target: number, director: string) {
  const scored = d.recipes.map((r) => ({ r, s: r.scores[director], l: r.scores[director].p_money - r.scores[director].p_worth }))
  const near = scored.filter((x) => Math.abs(x.l - target) <= 0.05)
  const pool = near.length ? near : [scored.reduce((a, b) => (Math.abs(b.l - target) < Math.abs(a.l - target) ? b : a))]
  return pool.reduce((a, b) => (b.s.p_worth + b.s.p_money > a.s.p_worth + a.s.p_money ? b : a)).r
}
