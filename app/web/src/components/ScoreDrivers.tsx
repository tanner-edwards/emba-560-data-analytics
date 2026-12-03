import { useMemo } from "react"
import { useData } from "@/lib/useData"
import type { Film } from "@/lib/data"
import { contributions, type Model, type ModelInputs } from "@/model/score"

// Each row groups the model parts that belong to one thing a person would recognize.
// Competition is left out on purpose (spec: hidden for upcoming films, and set to typical anyway).
export const DRIVERS: { key: string; label: string; parts: string[] }[] = [
  { key: "budget", label: "Budget", parts: ["budget"] },
  { key: "sequel", label: "Sequel", parts: ["sequel"] },
  { key: "genre", label: "Genre", parts: ["primary_genre"] },
  { key: "rating", label: "Rating", parts: ["mpaa_rating"] },
  { key: "runtime", label: "Runtime", parts: ["runtime_min"] },
  { key: "director", label: "Director's track record", parts: ["director_prior_films", "director_prior_hit_rate", "director_has_history"] },
  { key: "studio", label: "Studio's track record", parts: ["company_prior_films", "company_prior_hit_rate", "company_has_history"] },
  { key: "major", label: "Major studio producing", parts: ["major_producer"] },
  { key: "distributor", label: "Distributor", parts: ["distributor_group"] },
  { key: "origin", label: "Origin", parts: ["origin_group"] },
  { key: "weekday", label: "Opening day", parts: ["release_weekday"] },
]

const baselineCache = new WeakMap<Model, Record<string, number>>()

/** Average contribution of each model part across the 2000–2023 films: the "typical film" we compare against. */
function baseline(model: Model, films: Film[]) {
  let b = baselineCache.get(model)
  if (b) return b
  const pop = films.filter((f) => f.inPop)
  b = {}
  for (const f of pop) for (const [k, v] of Object.entries(contributions(model, f.x).parts)) b[k] = (b[k] ?? 0) + v / pop.length
  baselineCache.set(model, b)
  return b
}

const track = (n?: number | null, r?: number | null) =>
  n ? `${n} earlier film${n > 1 ? "s" : ""}${r != null ? `, ${Math.round(r * 100)}% winners` : ""}` : "no earlier films"
const usd = (v?: number | null) => (v == null ? "?" : v >= 1e9 ? `$${(v / 1e9).toFixed(1)}B` : v >= 1e6 ? `$${Math.round(v / 1e6)}M` : `$${Math.round(v / 1e3)}K`)

/** The value text shown under each driver's name, from the model inputs (plus names when we have them). */
export function driverValues(model: Model, x: ModelInputs, names: { director?: string } = {}): Partial<Record<string, string>> {
  const genre = x.primary_genre && model.keep_genres.includes(x.primary_genre) ? x.primary_genre : `${x.primary_genre ?? "?"} (counts as Other)`
  return {
    budget: usd(x.fin_budget), sequel: x.sequel ? "Yes" : "No", genre, rating: x.mpaa_rating ?? "?", runtime: `${x.runtime_min ?? "?"} min`,
    director: `${names.director ? `${names.director}: ` : ""}${track(x.director_prior_films, x.director_prior_hit_rate)}`,
    studio: track(x.company_prior_films, x.company_prior_hit_rate),
    major: x.major_producer ? "Yes" : "No", distributor: x.distributor_group ?? "?", origin: x.origin_group ?? "?", weekday: x.release_weekday ?? "?",
  }
}

const size = (v: number) => (Math.abs(v) >= 0.5 ? "big" : Math.abs(v) >= 0.2 ? "medium" : "small")

/** What pushes this film's chance up or down vs. a typical film, biggest first, as a diverging bar list. */
export function ScoreDrivers({ x, values }: { x: ModelInputs; values: Partial<Record<string, string>> }) {
  const { model, films } = useData()
  const rows = useMemo(() => {
    const base = baseline(model, films)
    const { parts } = contributions(model, x)
    return DRIVERS.map((d) => ({ ...d, push: d.parts.reduce((s, p) => s + (parts[p] ?? 0) - (base[p] ?? 0), 0) }))
      .filter((r) => Math.abs(r.push) >= 0.03)
      .sort((a, b) => Math.abs(b.push) - Math.abs(a.push))
  }, [model, films, x])
  const max = Math.max(0.5, ...rows.map((r) => Math.abs(r.push)))

  if (!rows.length) return <p className="text-sm text-muted-foreground">Nothing stands out: this looks like a typical film to the model.</p>
  return (
    <ul className="space-y-2.5">
      {rows.map((r) => {
        const up = r.push > 0
        const w = `${(Math.abs(r.push) / max) * 50}%`
        return (
          <li key={r.key} className="grid grid-cols-[minmax(0,1fr)_minmax(0,1.1fr)] items-center gap-3 sm:grid-cols-[minmax(0,1fr)_minmax(0,1.4fr)]">
            <div className="min-w-0">
              <div className="truncate text-sm font-medium">{r.label}</div>
              {values[r.key] && <div className="truncate text-xs text-muted-foreground">{values[r.key]}</div>}
            </div>
            <div>
              <div className="relative h-3 rounded-full bg-muted">
                <div className="absolute top-[-3px] left-1/2 h-[18px] w-px bg-foreground/40" />
                <div className="absolute top-0 h-full rounded-full"
                  style={{ width: w, left: up ? "50%" : undefined, right: up ? undefined : "50%", background: up ? "var(--signal-green)" : "var(--signal-red)" }} />
              </div>
              <div className={`mt-0.5 text-[11px] ${up ? "text-right" : "text-left"} text-muted-foreground`}>
                {up ? "▲ helps" : "▼ hurts"} · {size(r.push)}
              </div>
            </div>
          </li>
        )
      })}
    </ul>
  )
}
