import { useEffect, useState } from "react"
import { Link, useSearchParams } from "react-router-dom"
import { SignalLight } from "@/components/ChanceMeter"
import { Badge } from "@/components/ui/badge"
import { Card, CardContent } from "@/components/ui/card"
import { money, pct } from "@/lib/format"
import { hasTmdbKey, img, movieBasic } from "@/lib/tmdb"
import { useData } from "@/lib/useData"
import { notWide, outlook } from "@/model/outlook"
import { score } from "@/model/score"

const TONE = { good: "text-[var(--signal-green)]", money: "text-[var(--signal-amber)]", liked: "text-sky-300", long: "text-muted-foreground" }
const SORTS = [["date", "Release date"], ["money", "Makes money"], ["worth", "People like it"]] as const

const when = (d: string) => new Date(`${d}T12:00:00`).toLocaleDateString("en-US", { month: "short", day: "numeric", year: "numeric" })

export function ComingSoonPage() {
  const { upcoming, model } = useData()
  const [posters, setPosters] = useState<Record<number, string | null | undefined>>({})

  useEffect(() => {
    if (!hasTmdbKey) return
    let live = true
    Promise.allSettled(upcoming.map((u) => movieBasic(u.id).then((d) => [u.id, d.poster_path] as const))).then((rs) => {
      if (!live) return
      const map: Record<number, string | null | undefined> = {}
      for (const r of rs) if (r.status === "fulfilled") map[r.value[0]] = r.value[1]
      setPosters(map)
    })
    return () => { live = false }
  }, [upcoming])

  // Sort lives in the URL so Back from a film keeps it
  const [params, setParams] = useSearchParams()
  const sort = params.get("sort") ?? "date"
  const hasWorth = upcoming.some((u) => u.worth)
  const films = upcoming.map((u) => ({ u, chance: score(model, u.x), worth: u.worth?.p_worth }))
    .sort((a, b) => sort === "money" ? b.chance - a.chance
      : sort === "worth" ? (b.worth ?? -1) - (a.worth ?? -1)
      : a.u.date.localeCompare(b.u.date))

  return (
    <div className="space-y-6">
      <div>
        <h1 className="font-heading text-5xl leading-none">Coming soon</h1>
        <p className="max-w-2xl text-muted-foreground">
          20 films that haven't opened yet, scored before anyone knows how they'll do: will it make money, and will people like it? Open one to see what drives its chances.
        </p>
      </div>
      {hasWorth && (
        <div className="flex flex-wrap items-center gap-2 text-sm">
          <span className="text-muted-foreground">Sort by</span>
          <div className="flex overflow-hidden rounded-md border">
            {SORTS.map(([k, l]) => (
              <button key={k} onClick={() => setParams(k === "date" ? {} : { sort: k }, { replace: true, preventScrollReset: true })}
                className={`px-3 py-1 ${sort === k ? "bg-primary text-primary-foreground" : "text-muted-foreground hover:text-foreground"}`}>{l}</button>
            ))}
          </div>
        </div>
      )}
      <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-5">
        {films.map(({ u, chance, worth }) => {
          const look = worth != null ? outlook(chance, worth) : null
          const guessed = Object.values(u.expected).some(Boolean)
          const budget = u.budgetLow && u.budgetHigh && u.budgetLow !== u.budgetHigh
            ? `${money(u.budgetLow)}–${money(u.budgetHigh)}` : money(u.x.fin_budget)
          return (
            <Link key={u.id} to={`/coming-soon/${u.id}`}>
              <Card className="h-full overflow-hidden pt-0 transition hover:ring-2 hover:ring-primary">
                {posters[u.id]
                  ? <img src={img(posters[u.id], "w342")} alt={`${u.title} poster`} className="aspect-[2/3] w-full object-cover" />
                  : <div className="grid aspect-[2/3] w-full place-items-center bg-muted p-3 text-center font-heading text-2xl text-muted-foreground">{u.title}</div>}
                <CardContent className="space-y-2 text-sm">
                  <div className="font-medium leading-tight">{u.title}</div>
                  <div className="text-xs text-muted-foreground">{when(u.date)}</div>
                  <div className="flex items-center gap-3">
                    <SignalLight chance={chance} className="scale-50 -my-5 -mx-2 origin-left" />
                    <div className="flex gap-4">
                      <div>
                        <div className="font-heading text-3xl leading-none tabular-nums">{pct(chance)}</div>
                        <div className="text-[11px] text-muted-foreground">makes money</div>
                      </div>
                      {worth != null && (
                        <div>
                          <div className="font-heading text-3xl leading-none tabular-nums">{pct(worth)}</div>
                          <div className="text-[11px] text-muted-foreground">people like it</div>
                        </div>
                      )}
                    </div>
                  </div>
                  {look && <div className={`text-xs font-medium ${TONE[look.tone]}`}>{look.label}</div>}
                  {notWide(u.worth?.expected_wide) && <div className="text-[11px] text-muted-foreground">Limited release: "people like it" is a stretch here</div>}
                  <div className="text-xs text-muted-foreground">Budget {budget}</div>
                  {guessed && <Badge variant="outline" className="text-[10px] text-amber-400">some inputs expected</Badge>}
                </CardContent>
              </Card>
            </Link>
          )
        })}
      </div>
    </div>
  )
}
