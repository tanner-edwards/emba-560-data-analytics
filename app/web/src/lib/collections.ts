// Canned collections (app/pipeline/export_collections.py). Loaded on demand, separate from films.json.
/** A film in a list: its hook (the number the list is about) and one supporting number. */
export type Entry = [uid: string, hook: string, support: string]
export type CollectionStats = { n: number; with_money: number; budget: number; gross: number; wins: number; median_mult: number | null; critics: number | null; audiences: number | null }
export type Collection = { title: string; blurb: string; group: string; summary: string; stats: CollectionStats; chart: ChartRow[]; films: Entry[] }
/** Chart row in release order: uid, title, year, budget, US gross, return, critics %, audiences % */
export type ChartRow = [uid: string, title: string, year: number, budget: number, gross: number, mult: number, critics: number | null, audiences: number | null]
export type Franchise = {
  slug: string; name: string; n: number; gross: number; budget: number; win_rate: number; wins: number
  best: string; worst: string; cover: string; chart: ChartRow[]; films: Entry[]
}
export type Collections = { groups: { name: string; slugs: string[] }[]; collections: Record<string, Collection>; franchises: Franchise[] }

let cache: Promise<Collections> | null = null
export const loadCollections = () =>
  (cache ??= fetch(`${import.meta.env.BASE_URL}data/collections.json`).then((r) => {
    if (!r.ok) throw new Error("Could not load collections.json")
    return r.json() as Promise<Collections>
  }))
