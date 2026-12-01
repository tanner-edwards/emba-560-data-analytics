import { useEffect, useState } from "react"
import { Link } from "react-router-dom"
import { Poster, PosterRow } from "@/components/PosterRow"
import { loadCollections, type Collections } from "@/lib/collections"
import { pct } from "@/lib/format"

/** Browsable rows: franchises first, then each group of canned lists. Tapping "See all" opens the data view. */
export function CollectionRows() {
  const [c, setC] = useState<Collections | null>(null)
  useEffect(() => { loadCollections().then(setC, () => {}) }, [])
  if (!c) return null
  return (
    <div className="space-y-10">
      <section className="space-y-2">
        <div className="flex items-baseline justify-between gap-3">
          <div>
            <h3 className="font-heading text-2xl leading-none sm:text-3xl">Franchises</h3>
            <p className="text-xs text-muted-foreground">How each series did, film by film.</p>
          </div>
          <Link to="/collection/franchises" className="shrink-0 text-sm text-primary hover:underline">See all {c.franchises.length} →</Link>
        </div>
        <div className="flex snap-x scroll-px-1 gap-3 overflow-x-auto px-1 pb-2">
          {c.franchises.slice(0, 12).map((f) => (
            <Link key={f.slug} to={`/collection/${f.slug}`} className="w-28 shrink-0 snap-start transition hover:opacity-80 sm:w-32">
              <Poster uid={f.cover} bare />
              <div className="text-xs font-medium leading-tight">{f.name}</div>
              <div className="text-[11px] text-muted-foreground">{f.n} films · {pct(f.win_rate)} winners</div>
            </Link>
          ))}
        </div>
      </section>
      {c.groups.map((g) => (
        <div key={g.name} className="space-y-6">
          <h3 className="border-b pb-1 text-xs font-medium tracking-widest text-muted-foreground uppercase">{g.name}</h3>
          {g.slugs.map((s) => (
            <PosterRow key={s} title={c.collections[s].title} blurb={c.collections[s].blurb} to={`/collection/${s}`} films={c.collections[s].films} />
          ))}
        </div>
      ))}
    </div>
  )
}
