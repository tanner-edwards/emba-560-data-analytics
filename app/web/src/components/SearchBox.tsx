import { useEffect, useRef, useState } from "react"
import { useNavigate } from "react-router-dom"
import { Badge } from "@/components/ui/badge"
import { Input } from "@/components/ui/input"
import { useData } from "@/lib/useData"
import { hasTmdbKey, img, searchMovies } from "@/lib/tmdb"

type Hit = { id: number; title: string; year?: string; poster?: string | null; inData: boolean }

/** Movie search. `dropUp` opens results above the box (the phone's bottom bar); `onPick` runs after a film is chosen. */
export function SearchBox({ dropUp = false, autoFocus = false, onPick }: { dropUp?: boolean; autoFocus?: boolean; onPick?: () => void }) {
  const { films, filmsById } = useData()
  const [q, setQ] = useState("")
  const [hits, setHits] = useState<Hit[]>([])
  const [open, setOpen] = useState(false)
  const nav = useNavigate()
  const box = useRef<HTMLDivElement>(null)

  useEffect(() => {
    const query = q.trim()
    if (query.length < 2) return setHits([])
    let live = true
    const t = setTimeout(async () => {
      let res: Hit[]
      if (hasTmdbKey) {
        try {
          const r = await searchMovies(query)
          res = r.slice(0, 8).map((m) => ({ id: m.id, title: m.title, year: m.release_date?.slice(0, 4), poster: m.poster_path, inData: filmsById.has(m.id) }))
        } catch {
          res = []
        }
      } else {
        const ql = query.toLowerCase()
        res = films.filter((f) => f.id && f.title.toLowerCase().includes(ql)).slice(0, 8)
          .map((f) => ({ id: f.id!, title: f.title, year: String(f.year), poster: f.poster, inData: true }))
      }
      if (live) setHits(res)
    }, 250)
    return () => { live = false; clearTimeout(t) }
  }, [q, films, filmsById])

  useEffect(() => {
    const close = (e: MouseEvent) => { if (!box.current?.contains(e.target as Node)) setOpen(false) }
    document.addEventListener("mousedown", close)
    return () => document.removeEventListener("mousedown", close)
  }, [])

  const go = (id: number) => { setOpen(false); setQ(""); onPick?.(); nav(`/movie/${id}`) }

  return (
    <div ref={box} className="relative w-full">
      <Input
        value={q}
        placeholder="Search any movie…"
        autoFocus={autoFocus}
        className={dropUp ? "h-11 text-base" : undefined}
        aria-label="Search movies"
        onChange={(e) => { setQ(e.target.value); setOpen(true) }}
        onFocus={() => setOpen(true)}
        onKeyDown={(e) => { if (e.key === "Enter" && hits[0]) go(hits[0].id) }}
      />
      {open && hits.length > 0 && (
        <ul className={`absolute z-50 w-full overflow-hidden rounded-lg border bg-popover shadow-lg ${dropUp ? "bottom-full mb-2 flex flex-col-reverse" : "mt-1 min-w-80"}`}>
          {hits.map((h) => (
            <li key={h.id}>
              <button className="flex w-full items-center gap-3 px-3 py-2 text-left hover:bg-accent" onClick={() => go(h.id)}>
                {h.poster ? <img src={img(h.poster, "w185")} alt="" className="h-12 w-8 rounded object-cover" /> : <div className="h-12 w-8 rounded bg-muted" />}
                <span className="flex-1 truncate">{h.title} <span className="text-muted-foreground">{h.year}</span></span>
                {h.inData && <Badge variant="secondary">In our data</Badge>}
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}
