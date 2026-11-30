// TMDB client. The key lives in VITE_TMDB_KEY (a v3 API key or a v4 read-access token both work).
// Required notice: "This product uses the TMDB API but is not endorsed or certified by TMDB."

const KEY = import.meta.env.VITE_TMDB_KEY as string | undefined
const BASE = "https://api.themoviedb.org/3"

export const hasTmdbKey = Boolean(KEY)

async function tmdb<T>(path: string, params: Record<string, string> = {}): Promise<T> {
  if (!KEY) throw new Error("TMDB key missing: set VITE_TMDB_KEY in app/web/.env.local")
  const bearer = KEY.length > 40
  const q = new URLSearchParams({ ...params, ...(bearer ? {} : { api_key: KEY }) })
  const r = await fetch(`${BASE}${path}?${q}`, bearer ? { headers: { Authorization: `Bearer ${KEY}` } } : undefined)
  if (!r.ok) throw new Error(`TMDB ${r.status} on ${path}`)
  return r.json() as Promise<T>
}

export const img = (path: string | null | undefined, size: "w185" | "w342" | "w500" | "w1280" | "original" = "w342") =>
  path ? `https://image.tmdb.org/t/p/${size}${path}` : undefined

export type SearchResult = { id: number; title: string; release_date?: string; poster_path?: string | null; popularity: number }

export const searchMovies = (query: string) =>
  tmdb<{ results: SearchResult[] }>("/search/movie", { query, include_adult: "false" }).then((r) => r.results)

export type MovieDetails = {
  id: number
  title: string
  tagline?: string
  overview?: string
  release_date?: string
  runtime?: number | null
  budget?: number
  revenue?: number
  poster_path?: string | null
  backdrop_path?: string | null
  genres: { id: number; name: string }[]
  production_companies: { id: number; name: string }[]
  production_countries: { iso_3166_1: string; name: string }[]
  belongs_to_collection?: { id: number; name: string } | null
  credits?: { cast: { name: string; character: string; profile_path?: string | null; order: number }[]; crew: { name: string; job: string }[] }
  release_dates?: { results: { iso_3166_1: string; release_dates: { certification: string; release_date: string; type: number }[] }[] }
  videos?: { results: { key: string; site: string; type: string; official: boolean }[] }
}

export const movieDetails = (id: number) =>
  tmdb<MovieDetails>(`/movie/${id}`, { append_to_response: "credits,release_dates,videos" })

/** Just the basics (poster, backdrop), for card grids. */
export const movieBasic = (id: number) => tmdb<MovieDetails>(`/movie/${id}`)

export const collectionParts = (id: number) =>
  tmdb<{ parts: { id: number; release_date?: string }[] }>(`/collection/${id}`).then((r) => r.parts)

/** Budget (USD) from Wikidata (P2130, USD unit only), looked up by TMDB movie id (P4947). */
export async function wikidataBudget(tmdbId: number): Promise<number | null> {
  const sparql = `SELECT ?amount WHERE { ?film wdt:P4947 "${tmdbId}". ?film p:P2130/psv:P2130 ?v. ?v wikibase:quantityAmount ?amount; wikibase:quantityUnit wd:Q4917. } LIMIT 1`
  try {
    const r = await fetch(`https://query.wikidata.org/sparql?format=json&query=${encodeURIComponent(sparql)}`)
    if (!r.ok) return null
    const j = await r.json()
    const v = Number(j.results.bindings[0]?.amount?.value)
    return Number.isFinite(v) && v > 0 ? v : null
  } catch {
    return null
  }
}
