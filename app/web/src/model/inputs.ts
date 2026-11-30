// Turn a TMDB movie into model inputs, following the rules in notebooks/01_clean_dataset.ipynb (cells 36–39).
// Anything we had to guess is listed in `expected`, so the UI can label it.
import type { AppData, BudgetMedians, History, Studios } from "@/lib/data"
import { collectionParts, type MovieDetails, wikidataBudget } from "@/lib/tmdb"
import type { ModelInputs } from "./score"

export type BudgetSource = "our data" | "TMDB" | "Wikidata" | "estimate from similar films"

export type Prepared = {
  x: ModelInputs
  expected: Partial<Record<keyof ModelInputs, string>>
  budgetSource: BudgetSource
  director: string[]
  companies: string[]
  releaseDate?: string
}

const lower = (s: string) => s.trim().toLowerCase()

/** Earlier films only (strictly before `date`), pooled over every listed name, as in 01_clean cell 38. */
export function trackRecord(hist: History["director"], names: string[], date: string | undefined) {
  const prev = names.flatMap((n) => hist[lower(n)] ?? []).filter(([d]) => !date || d < date)
  const scored = prev.filter(([, h]) => h != null) as [string, 0 | 1][]
  return { films: prev.length, hitRate: scored.length ? scored.reduce((a, [, h]) => a + h, 0) / scored.length : null }
}

/** Company names in our data's spelling: post-2023 renames go through the alias map (may expand to several). */
export function canonicalCompanies(studios: Studios, names: string[]) {
  return names.flatMap((n) => (studios.alias[lower(n)] ?? lower(n)).split("|"))
}

export function weekdayGroup(date: string | undefined): string | null {
  if (!date) return null
  const d = new Date(`${date}T12:00:00Z`).getUTCDay()
  return d === 3 ? "Wednesday" : d === 5 ? "Friday" : "Other day"
}

export function distributorGroup(studios: Studios, name: string | undefined): string | null {
  if (!name) return null
  const studio = studios.studio[name] ?? name
  for (const [g, members] of Object.entries(studios.groups)) if (members.includes(studio)) return g
  return "Other"
}

export function budgetEstimate(med: BudgetMedians, genre: string | null | undefined, dgroup: string | null | undefined, sequel: number, year: number) {
  const band = year <= 2007 ? "2000-07" : year <= 2015 ? "2008-15" : "2016-23"
  const g = genre ?? "", d = dgroup === "Blank" || !dgroup ? "Other" : dgroup
  const tries: [string, string][] = [
    ["primary_genre|dgroup|sequel|band", `${g}|${d}|${sequel}|${band}`],
    ["primary_genre|dgroup|sequel", `${g}|${d}|${sequel}`],
    ["primary_genre|dgroup", `${g}|${d}`],
    ["primary_genre", g],
  ]
  for (const [level, key] of tries) {
    const hit = med[level]?.[key]
    if (hit) return hit[0]
  }
  return med.overall
}

const ROMAN: Record<string, number> = { II: 2, III: 3, IV: 4, V: 5, VI: 6, VII: 7, VIII: 8, IX: 9, X: 10 }
const WORDS: Record<string, number> = { two: 2, three: 3, four: 4, five: 5, second: 2, third: 3, fourth: 4 }
const PATS: RegExp[] = [
  /\b(?:part|chapter|episode|vol\.?|volume)\s+(\d+|[ivx]+|two|three|four|five)\b/i,
  /(?<!^)\b(\d)\b(?!\d)(?=\s*(?::|-|–|$|\())/,
  /\b(II|III|IV|VI|VII|VIII|IX)\b(?=\s*(?::|-|–|$|\())/,
]

/** Installment number in a title (01_clean cell 37), or null. */
export function installment(title: string): number | null {
  for (const p of PATS) {
    const m = title.trim().match(p)
    if (m) {
      const v = m[1]
      const n = /^\d+$/.test(v) ? Number(v) : ROMAN[v.toUpperCase()] ?? WORDS[v.toLowerCase()]
      if (n && n >= 2 && n <= 12) return n
    }
  }
  return null
}

function usRelease(d: MovieDetails) {
  const us = d.release_dates?.results.find((r) => r.iso_3166_1 === "US")?.release_dates ?? []
  const theatrical = us.filter((r) => r.type === 3).sort((a, b) => a.release_date.localeCompare(b.release_date))[0]
  const cert = us.map((r) => r.certification).find((c) => c)
  return { date: theatrical?.release_date.slice(0, 10) ?? d.release_date ?? undefined, cert }
}

/** Model inputs for a film that isn't in our data, built from TMDB (+ Wikidata / our medians for budget). */
export async function inputsFromTmdb(data: AppData, d: MovieDetails): Promise<Prepared> {
  const { studios, history, ratingNorms, budgetMedians, model } = data
  const expected: Prepared["expected"] = {}
  const { date, cert } = usRelease(d)
  const year = date ? Number(date.slice(0, 4)) : new Date().getFullYear()

  const genre = d.genres[0]?.name ?? null
  if (!genre) expected.primary_genre = "TMDB lists no genre"

  let rating = cert && ["G", "PG", "PG-13", "R", "NC-17", "NR"].includes(cert) ? cert : null
  if (!rating) {
    rating = (genre && ratingNorms.by_genre[genre]) || ratingNorms.overall
    expected.mpaa_rating = `not rated yet; most common for ${genre ?? "films"}`
  }

  const countries = d.production_countries.map((c) => c.name)
  const origin = !countries.length ? null
    : countries.length === 1 && countries[0] === "United States of America" ? "US only"
    : countries.includes("United States of America") ? "US co-production" : "non-US"
  if (!origin) expected.origin_group = "TMDB lists no country"

  const companyNames = d.production_companies.map((c) => c.name)
  const majorProducer = new RegExp(studios.major_producer_pattern).test(companyNames.join(", ").toLowerCase()) ? 1 : 0

  // TMDB has no distributor field: guess from the first production company that is a known distributor.
  const known = companyNames.map((n) => distributorGroup(studios, n)).find((g) => g && g !== "Other")
  const dgroup = known ?? "Other"
  expected.distributor_group = known ? "guessed from production companies" : "unknown distributor"

  let sequel = 0
  if (d.belongs_to_collection) {
    try {
      const parts = await collectionParts(d.belongs_to_collection.id)
      sequel = parts.some((p) => p.id !== d.id && p.release_date && date && p.release_date < date) ? 1 : 0
    } catch { /* keep title rule */ }
  }
  const n = installment(d.title)
  if (!sequel && n && (d.belongs_to_collection || /\b(?:part|chapter|episode|vol\.?|volume)\s|\b(?:II|III|IV|VI|VII|VIII|IX)\b/i.test(d.title))) sequel = 1

  const directors = d.credits?.crew.filter((c) => c.job === "Director").map((c) => c.name) ?? []
  const dir = trackRecord(history.director, directors, date)
  const comp = trackRecord(history.company, canonicalCompanies(studios, companyNames), date)
  if (year > 2023) {
    expected.director_prior_hit_rate = "track record stops at 2023"
    expected.company_prior_hit_rate = "track record stops at 2023"
  }

  let budget: number | null = d.budget && d.budget >= 1e5 ? d.budget : null
  let budgetSource: BudgetSource = "TMDB"
  if (!budget) {
    budget = await wikidataBudget(d.id)
    budgetSource = "Wikidata"
  }
  if (!budget) {
    budget = budgetEstimate(budgetMedians, genre, dgroup, sequel, year)
    budgetSource = "estimate from similar films"
    expected.fin_budget = "estimated from similar films"
  }

  expected.rating_overlap_competition = "typical value"
  if (!d.runtime) expected.runtime_min = "TMDB lists no runtime"

  return {
    x: {
      fin_budget: budget, log_budget: Math.log10(budget), runtime_min: d.runtime || null, sequel, major_producer: majorProducer,
      director_prior_films: dir.films, director_prior_hit_rate: dir.hitRate,
      company_prior_films: comp.films, company_prior_hit_rate: comp.hitRate,
      rating_overlap_competition: model.competition_typical,
      mpaa_rating: rating, primary_genre: genre, origin_group: origin, distributor_group: dgroup, release_weekday: weekdayGroup(date),
    },
    expected, budgetSource, director: directors, companies: companyNames, releaseDate: date,
  }
}
