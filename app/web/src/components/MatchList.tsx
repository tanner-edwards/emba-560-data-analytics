import { useState } from "react"
import { Link } from "react-router-dom"
import { pct, times } from "@/lib/format"
import { img } from "@/lib/tmdb"
import { useData } from "@/lib/useData"

export type MatchItem = { title: string; year: number; id: number | null; match: number; mult: number | null; winner?: boolean }

/** Closest real films: top 8 as posters, then "See the N closest" as a list. Used by Build a movie and Worth it?. */
export function MatchList({ items, note, showResult = false }: { items: MatchItem[]; note: string; showResult?: boolean }) {
  const { filmsById } = useData()
  const [all, setAll] = useState(false)
  if (!items.length) return null
  const key = (e: MatchItem) => `${e.title}-${e.year}`
  return (
    <div>
      <div className="mb-2 text-sm text-muted-foreground">{note}</div>
      <div className="flex gap-3 overflow-x-auto pb-1">
        {items.slice(0, 8).map((e) => {
          const f = e.id ? filmsById.get(e.id) : undefined
          const body = (
            <div className="w-24 shrink-0 text-xs">
              {f?.poster ? <img src={img(f.poster, "w185")} alt="" className="mb-1 aspect-[2/3] w-full rounded-md object-cover" /> : <div className="mb-1 aspect-[2/3] rounded-md bg-muted" />}
              <div className="font-medium leading-tight">{e.title}</div>
              <div className="text-muted-foreground">{e.year} · <span className={e.match >= 0.8 ? "text-primary" : ""}>{pct(e.match)} match</span></div>
              {showResult && e.winner != null && (
                <div className={e.winner ? "text-[var(--signal-green)]" : "text-muted-foreground"}>{e.winner ? "Winner" : "Not a winner"} · {times(e.mult)}</div>
              )}
            </div>
          )
          return e.id ? <Link key={key(e)} to={`/movie/${e.id}`} className="hover:opacity-80">{body}</Link> : <div key={key(e)}>{body}</div>
        })}
      </div>
      {items.length > 8 && (
        <button onClick={() => setAll((v) => !v)} className="mt-2 text-sm text-primary hover:underline">
          {all ? "Show fewer" : `See the ${items.length} closest`}
        </button>
      )}
      {all && items.length > 8 && (
        <ul className="mt-2 grid gap-x-6 gap-y-1 text-sm sm:grid-cols-2">
          {items.map((e) => (
            <li key={key(e)} className="flex justify-between gap-3 border-b border-border/50 py-1">
              {e.id ? <Link to={`/movie/${e.id}`} className="truncate hover:text-primary">{e.title} <span className="text-muted-foreground">({e.year})</span></Link>
                : <span className="truncate">{e.title} <span className="text-muted-foreground">({e.year})</span></span>}
              <span className="shrink-0 tabular-nums text-muted-foreground">{pct(e.match)} match · {times(e.mult)}</span>
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}
