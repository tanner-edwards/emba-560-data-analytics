// Generic scorer for a flattened logistic pipeline (budget spline + scaled numerics + one-hot categories).
// Used by the money <-> worth-seeing slider (side study models in slider.json).
import { budgetLogit, type Model } from "@/model/score"

export type FlatModel = Pick<Model, "intercept" | "budget_curve" | "numeric" | "categorical">
export type FlatInputs = Record<string, number | string | null | undefined>

const isNum = (v: unknown): v is number => typeof v === "number" && Number.isFinite(v)

/** Probability from a flattened model. Missing numbers take the training median; unseen categories add 0 (like sklearn). */
export function scoreFlat(m: FlatModel, x: FlatInputs): number {
  const lb = isNum(x.log_budget) ? x.log_budget : isNum(x.fin_budget) && x.fin_budget > 0 ? Math.log10(x.fin_budget) : null
  let z = m.intercept + budgetLogit(m as Model, lb)
  for (const [f, s] of Object.entries(m.numeric)) {
    const v = x[f]
    z += ((isNum(v) ? v : s.median) - s.mean) / s.scale * s.coef
  }
  for (const [f, s] of Object.entries(m.categorical)) {
    const v = x[f]
    z += s.levels[v == null || v === "" ? s.mode : String(v)] ?? 0
  }
  return 1 / (1 + Math.exp(-z))
}
