// "Real films like this" for Build a movie: score every film with a known result by how many of Build's inputs it shares.
import type { Film } from "@/lib/data"
import type { MatchItem } from "@/components/MatchList"
import type { ModelInputs } from "@/model/score"

// Same bins as the worth-seeing slider, so "budget size" and "runtime" mean the same thing on both pages.
const budgetTier = (b: number) => (b <= 10e6 ? 0 : b <= 30e6 ? 1 : b <= 80e6 ? 2 : 3)
const runtimeBand = (r: number) => (r < 95 ? 0 : r < 110 ? 1 : r < 125 ? 2 : 3)
/** Track record as a level: none yet, under half winners, half or more winners. */
const record = (films: number | null | undefined, rate: number | null | undefined) =>
  !films || rate == null ? "new" : rate >= 0.5 ? "hits" : "mixed"

/** The 11 inputs Build shows, reduced to comparable values. */
export function signature(x: ModelInputs, keepGenres: string[]) {
  const genre = x.primary_genre && keepGenres.includes(x.primary_genre) ? x.primary_genre : "Other"
  const dist = !x.distributor_group || x.distributor_group === "Blank" ? "Other" : x.distributor_group
  return [
    budgetTier(x.fin_budget ?? 30e6), runtimeBand(x.runtime_min ?? 105), genre, x.mpaa_rating === "NC-17" ? "R" : x.mpaa_rating ?? "",
    dist, x.release_weekday ?? "", x.origin_group ?? "", x.sequel ?? 0, x.major_producer ?? 0,
    record(x.director_prior_films, x.director_prior_hit_rate), record(x.company_prior_films, x.company_prior_hit_rate),
  ]
}

export function closestFilms(films: Film[], x: ModelInputs, keepGenres: string[], exclude?: number | null, n = 40): MatchItem[] {
  const me = signature(x, keepGenres)
  return films
    .filter((f) => f.inPop && f.mult != null && f.id !== exclude)
    .map((f) => {
      const s = signature(f.x, keepGenres)
      return { f, hits: s.filter((v, i) => v === me[i]).length }
    })
    .sort((a, b) => b.hits - a.hits || (b.f.mult ?? 0) - (a.f.mult ?? 0))
    .slice(0, n)
    .map(({ f, hits }) => ({ title: f.title, year: f.year, id: f.id ?? null, match: hits / me.length, mult: f.mult ?? null, winner: f.winner }))
}
