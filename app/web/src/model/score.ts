// The A10 winner model as plain math. Mirrors fit_final's prep_w (app/pipeline/model_spec.py) and
// flat_score (app/pipeline/export_app_data.py). Parity with sklearn is checked in __tests__/parity.test.ts.

export type ModelInputs = {
  fin_budget?: number | null
  log_budget?: number | null
  runtime_min?: number | null
  sequel?: number | null
  major_producer?: number | null
  director_prior_films?: number | null
  director_prior_hit_rate?: number | null
  company_prior_films?: number | null
  company_prior_hit_rate?: number | null
  rating_overlap_competition?: number | null
  mpaa_rating?: string | null
  primary_genre?: string | null
  origin_group?: string | null
  distributor_group?: string | null
  release_weekday?: string | null
}

export type Model = {
  intercept: number
  budget_curve: { lo: number; hi: number; breaks: number[]; coefs: number[][]; median: number }
  numeric: Record<string, { median: number; mean: number; scale: number; coef: number }>
  categorical: Record<string, { levels: Record<string, number>; mode: string }>
  keep_genres: string[]
  competition_typical: number
}

const isNum = (v: unknown): v is number => typeof v === "number" && Number.isFinite(v)

export function budgetLogit(m: Model, logBudget: number | null | undefined): number {
  const bc = m.budget_curve
  const x = Math.min(Math.max(isNum(logBudget) ? logBudget : bc.median, bc.lo), bc.hi)
  let i = bc.breaks.length - 1
  while (i > 0 && bc.breaks[i] > x) i--
  i = Math.min(i, bc.coefs.length - 1)
  const dx = x - bc.breaks[i]
  const [a, b, c, d] = bc.coefs[i]
  return ((a * dx + b) * dx + c) * dx + d
}

/** Model inputs after the training-time transformations (what the coefficients see). */
export function prepare(m: Model, x: ModelInputs) {
  const logBudget = isNum(x.log_budget) ? x.log_budget : isNum(x.fin_budget) && x.fin_budget > 0 ? Math.log10(x.fin_budget) : null
  const num: Record<string, number | null> = {
    runtime_min: x.runtime_min ?? null,
    sequel: x.sequel ?? null,
    major_producer: x.major_producer ?? null,
    director_prior_films: x.director_prior_films ?? null,
    director_prior_hit_rate: x.director_prior_hit_rate ?? null,
    director_has_history: isNum(x.director_prior_hit_rate) ? 1 : 0,
    company_prior_films: x.company_prior_films ?? null,
    company_prior_hit_rate: x.company_prior_hit_rate ?? null,
    company_has_history: isNum(x.company_prior_hit_rate) ? 1 : 0,
    rating_overlap_competition: x.rating_overlap_competition ?? null,
  }
  const cat: Record<string, string> = {}
  for (const [f, p] of Object.entries(m.categorical)) {
    let v = (x as Record<string, unknown>)[f] as string | null | undefined
    if (f === "mpaa_rating" && v === "NC-17") v = "R"
    if (f === "primary_genre") v = v && m.keep_genres.includes(v) ? v : "Other"
    if (v == null || v === "") v = p.mode
    if (f === "distributor_group" && v === "Blank") v = "Other"
    cat[f] = v
  }
  return { logBudget, num, cat }
}

/** Log-odds of being a winner, split into each input's contribution (handy for "what moved the chance"). */
export function contributions(m: Model, x: ModelInputs) {
  const p = prepare(m, x)
  const parts: Record<string, number> = { budget: budgetLogit(m, p.logBudget) }
  for (const [f, s] of Object.entries(m.numeric)) {
    const v = p.num[f]
    parts[f] = ((isNum(v) ? v : s.median) - s.mean) / s.scale * s.coef
  }
  for (const [f, s] of Object.entries(m.categorical)) parts[f] = s.levels[p.cat[f]] ?? 0
  return { intercept: m.intercept, parts }
}

/** Winner chance, 0–1. */
export function score(m: Model, x: ModelInputs): number {
  const { intercept, parts } = contributions(m, x)
  const z = Object.values(parts).reduce((a, b) => a + b, intercept)
  return 1 / (1 + Math.exp(-z))
}
