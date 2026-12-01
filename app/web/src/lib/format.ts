export const money = (v?: number | null) => {
  if (v == null || !Number.isFinite(v)) return "—"
  const a = Math.abs(v)
  return a >= 1e9 ? `$${(v / 1e9).toFixed(2)}B` : a >= 1e6 ? `$${(v / 1e6).toFixed(a >= 1e8 ? 0 : 1)}M` : `$${Math.round(v / 1e3)}K`
}

export const pct = (v?: number | null) => (v == null ? "—" : `${Math.round(v * 100)}%`)

export const times = (v?: number | null) => (v == null ? "—" : `${v >= 10 ? v.toFixed(0) : v.toFixed(1)}×`)
