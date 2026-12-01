import type { ReactNode } from "react"
import { Link } from "react-router-dom"
import type { Entry } from "@/lib/collections"
import { img } from "@/lib/tmdb"
import type { Film } from "@/lib/data"
import { useData } from "@/lib/useData"

const byUid = new WeakMap<Film[], Map<string, Film>>()
function useFilm(uid: string) {
  const { films } = useData()
  let m = byUid.get(films)
  if (!m) { m = new Map(films.map((f) => [f.uid, f])); byUid.set(films, m) }
  return m.get(uid)
}

/** One poster with a title and a short stat line; links to the movie page. */
export function Poster({ uid, note, sub, rank, className = "", bare = false }: { uid: string; note?: ReactNode; sub?: ReactNode; rank?: number; className?: string; bare?: boolean }) {
  const f = useFilm(uid)
  if (!f) return null
  const body = (
    <div className={`text-xs ${className}`}>
      <div className="relative mb-1.5">
        {f.poster ? <img src={img(f.poster, "w342")} alt="" loading="lazy" className="aspect-[2/3] w-full rounded-lg object-cover" />
          : <div className="grid aspect-[2/3] place-items-center rounded-lg bg-muted p-2 text-center font-heading text-lg text-muted-foreground">{f.title}</div>}
        {rank != null && <span className="absolute top-1.5 left-1.5 rounded-md bg-background/85 px-1.5 py-0.5 font-heading text-base leading-none">{rank}</span>}
      </div>
      {!bare && <div className="line-clamp-2 font-medium leading-tight">{f.title} <span className="font-normal text-muted-foreground">{f.year}</span></div>}
      {note && <div className="mt-0.5 line-clamp-2 font-medium text-primary">{note}</div>}
      {sub && <div className="line-clamp-2 text-foreground/75">{sub}</div>}
    </div>
  )
  if (bare) return body
  return f.id ? <Link to={`/movie/${f.id}`} className="block transition hover:opacity-80">{body}</Link> : body
}

/** A titled, sideways-scrolling row of posters with a "See all" link. */
export function PosterRow({ title, blurb, to, films, max = 12 }: { title: string; blurb?: string; to: string; films: Entry[]; max?: number }) {
  return (
    <section className="space-y-2">
      <div className="flex items-baseline justify-between gap-3">
        <div className="min-w-0">
          <h3 className="font-heading text-2xl leading-none sm:text-3xl">{title}</h3>
          {blurb && <p className="truncate text-xs text-muted-foreground">{blurb}</p>}
        </div>
        <Link to={to} className="shrink-0 text-sm text-primary hover:underline">See all {films.length} →</Link>
      </div>
      <div className="flex snap-x scroll-px-1 gap-3 overflow-x-auto px-1 pb-2">
        {films.slice(0, max).map(([uid, hook, support], i) => <Poster key={uid} uid={uid} note={hook} sub={support} rank={i + 1} className="w-28 shrink-0 snap-start sm:w-32" />)}
      </div>
    </section>
  )
}
