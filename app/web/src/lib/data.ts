import type { Model, ModelInputs } from "@/model/score"

export type Film = {
  uid: string
  id?: number
  title: string
  year: number
  date?: string
  poster?: string
  budget: number
  gross?: number
  /** Worldwide gross (post-release, display only) */
  world?: number
  /** Rotten Tomatoes critic and audience scores, % positive (post-release, display only) */
  critics?: number | null
  audiences?: number | null
  mult?: number
  winner?: boolean
  inPop: boolean
  genre?: string
  genres?: string
  rating?: string
  studio?: string
  director?: string
  companies?: string
  chance: number
  chanceSrc: "oof" | "app"
  x: ModelInputs
}

export type Upcoming = {
  id: number
  title: string
  date: string
  director?: string
  companies?: string
  distributor?: string
  budgetLow?: number
  budgetHigh?: number
  budgetConfidence: string
  expected: Record<string, boolean>
  notes?: string
  x: ModelInputs
  /** "Will people like it?" from the worth-seeing side study (upcoming_worth.json); missing if that file isn't there */
  worth?: UpcomingWorth
}

export type UpcomingWorth = {
  p_worth: number
  creative_type: string
  source_group: string
  director_critic: number | null
  director_scored: number
  expected_wide: string
  release_pattern: string | null
  confidence: string
}

export type History = Record<"director" | "company", Record<string, [string, 0 | 1 | null][]>>
export type Studios = {
  studio: Record<string, string>
  groups: Record<string, string[]>
  alias: Record<string, string>
  major_producer_pattern: string
}
export type BudgetMedians = { overall: number } & Record<string, Record<string, [number, number]>>
export type RatingNorms = { by_genre: Record<string, string>; overall: string }
export type Phrases = Record<string, string[]>

export type AppData = {
  model: Model
  films: Film[]
  filmsById: Map<number, Film>
  history: History
  studios: Studios
  budgetMedians: BudgetMedians
  ratingNorms: RatingNorms
  upcoming: Upcoming[]
  phrases: Phrases
}

const get = <T,>(name: string): Promise<T> =>
  fetch(`${import.meta.env.BASE_URL}data/${name}.json`).then((r) => {
    if (!r.ok) throw new Error(`Could not load ${name}.json`)
    return r.json() as Promise<T>
  })

let cache: Promise<AppData> | null = null

export function loadData(): Promise<AppData> {
  cache ??= Promise.all([
    get<Model>("model"), get<Film[]>("films"), get<History>("history"), get<Studios>("studios"),
    get<BudgetMedians>("budget_medians"), get<RatingNorms>("rating_norms"), get<Upcoming[]>("upcoming"), get<Phrases>("phrases"),
    get<Record<string, UpcomingWorth>>("upcoming_worth").catch(() => ({} as Record<string, UpcomingWorth>)),
  ]).then(([model, films, history, studios, budgetMedians, ratingNorms, upcoming, phrases, worth]) => ({
    model, films, history, studios, budgetMedians, ratingNorms, phrases,
    upcoming: upcoming.map((u) => ({ ...u, worth: worth[String(u.id)] })),
    filmsById: new Map(films.filter((f) => f.id != null).map((f) => [f.id!, f])),
  }))
  return cache
}
