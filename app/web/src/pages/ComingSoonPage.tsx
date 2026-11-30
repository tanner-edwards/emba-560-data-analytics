import { useEffect, useState } from "react"
import { Link } from "react-router-dom"
import { SignalLight } from "@/components/ChanceMeter"
import { Badge } from "@/components/ui/badge"
import { Card, CardContent } from "@/components/ui/card"
import { money, pct } from "@/lib/format"
import { hasTmdbKey, img, movieBasic } from "@/lib/tmdb"
import { useData } from "@/lib/useData"
import { score } from "@/model/score"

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

  const films = [...upcoming].sort((a, b) => a.date.localeCompare(b.date))

  return (
    <div className="space-y-6">
      <div>
        <h1 className="font-heading text-5xl leading-none">Coming soon</h1>
        <p className="max-w-2xl text-muted-foreground">
          20 films that haven't opened yet, scored before anyone knows how they'll do. Open one to change its inputs and see how the chance moves.
        </p>
      </div>
      <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-5">
        {films.map((u) => {
          const chance = score(model, u.x)
          const guessed = Object.values(u.expected).some(Boolean)
          const budget = u.budgetLow && u.budgetHigh && u.budgetLow !== u.budgetHigh
            ? `${money(u.budgetLow)}–${money(u.budgetHigh)}` : money(u.x.fin_budget)
          return (
            <Link key={u.id} to={`/build?upcoming=${u.id}`}>
              <Card className="h-full overflow-hidden pt-0 transition hover:ring-2 hover:ring-primary">
                {posters[u.id]
                  ? <img src={img(posters[u.id], "w342")} alt={`${u.title} poster`} className="aspect-[2/3] w-full object-cover" />
                  : <div className="grid aspect-[2/3] w-full place-items-center bg-muted p-3 text-center font-heading text-2xl text-muted-foreground">{u.title}</div>}
                <CardContent className="space-y-2 text-sm">
                  <div className="font-medium leading-tight">{u.title}</div>
                  <div className="text-xs text-muted-foreground">{when(u.date)}</div>
                  <div className="flex items-center gap-3">
                    <SignalLight chance={chance} className="scale-50 -my-5 -mx-2 origin-left" />
                    <div>
                      <div className="font-heading text-3xl leading-none tabular-nums">{pct(chance)}</div>
                      <div className="text-[11px] text-muted-foreground">chance of a winner</div>
                    </div>
                  </div>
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
