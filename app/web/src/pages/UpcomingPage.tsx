import { useEffect, useState } from "react"
import { Link, useParams } from "react-router-dom"
import { ChanceMeter } from "@/components/ChanceMeter"
import { ScoreDrivers } from "@/components/ScoreDrivers"
import { Badge } from "@/components/ui/badge"
import { buttonVariants } from "@/components/ui/button"
import { Card, CardContent } from "@/components/ui/card"
import { money, pct } from "@/lib/format"
import { hasTmdbKey, img, movieDetails, type MovieDetails } from "@/lib/tmdb"
import { useData } from "@/lib/useData"
import { notWide, outlook, WORTH_CUTS, WORTH_WORDS } from "@/model/outlook"
import { score } from "@/model/score"

const when = (d: string) => new Date(`${d}T12:00:00`).toLocaleDateString("en-US", { weekday: "long", month: "long", day: "numeric", year: "numeric" })
const track = (n?: number | null, r?: number | null) => (n ? `${n} earlier film${n > 1 ? "s" : ""}${r != null ? `, ${pct(r)} winners` : ""}` : "no earlier films")

function Fact({ label, value, expected }: { label: string; value: string; expected?: boolean }) {
  return (
    <div className="min-w-0">
      <div className="flex items-baseline gap-2 text-xs text-muted-foreground">
        {label}
        {expected && <span className="text-[10px] text-amber-400">expected</span>}
      </div>
      <div className="text-sm font-medium">{value}</div>
    </div>
  )
}

export function UpcomingPage() {
  const id = Number(useParams().id)
  const { upcoming, model } = useData()
  const u = upcoming.find((f) => f.id === id)
  const [tm, setTm] = useState<MovieDetails | null>(null)

  useEffect(() => {
    setTm(null)
    if (!hasTmdbKey || !u) return
    let live = true
    movieDetails(id).then((d) => live && setTm(d)).catch(() => {})
    return () => { live = false }
  }, [id, u])

  const back = <Link to="/coming-soon" className="inline-flex items-center gap-1 text-sm text-muted-foreground hover:text-foreground">← Coming soon</Link>
  if (!u) return <div className="space-y-4">{back}<p>That film isn't on our coming-soon list.</p></div>

  const x = u.x
  const ex = u.expected
  const chance = score(model, x)
  const w = u.worth
  const look = w ? outlook(chance, w.p_worth) : null
  const critic = w ? (w.director_scored ? `${Math.round(w.director_critic ?? 0)}% avg. with critics over ${w.director_scored} earlier film${w.director_scored > 1 ? "s" : ""}` : "no reviewed films in our data") : null
  const trailer = tm?.videos?.results.find((v) => v.site === "YouTube" && v.type === "Trailer")
  const budget = u.budgetLow && u.budgetHigh && u.budgetLow !== u.budgetHigh ? `${money(x.fin_budget)} (range ${money(u.budgetLow)}–${money(u.budgetHigh)})` : money(x.fin_budget)
  const genre = x.primary_genre && model.keep_genres.includes(x.primary_genre) ? x.primary_genre : `${x.primary_genre ?? "?"} (counts as Other)`

  const values = {
    budget: budget, sequel: x.sequel ? "Yes" : "No", genre, rating: x.mpaa_rating ?? "?", runtime: `${x.runtime_min ?? "?"} min`,
    director: `${u.director ?? "?"}: ${track(x.director_prior_films, x.director_prior_hit_rate)}`,
    studio: `${track(x.company_prior_films, x.company_prior_hit_rate)}`,
    major: x.major_producer ? "Yes" : "No", distributor: `${x.distributor_group}${u.distributor ? ` (${u.distributor})` : ""}`,
    origin: x.origin_group ?? "?", weekday: x.release_weekday ?? "?",
  }

  return (
    <div className="space-y-6">
      {back}

      <section className="relative overflow-hidden rounded-2xl border">
        {tm?.backdrop_path && <img src={img(tm.backdrop_path, "w1280")} alt="" className="absolute inset-0 h-full w-full object-cover opacity-25" />}
        <div className="relative space-y-3 p-5 sm:p-8">
          <h1 className="font-heading text-5xl leading-none sm:text-6xl">{u.title}</h1>
          <div className="flex flex-wrap items-center gap-2 text-sm text-muted-foreground">
            <span>Opens {when(u.date)}</span>
            <Badge variant="outline">Not out yet</Badge>
          </div>
          {tm?.overview && <p className="max-w-2xl text-sm leading-relaxed">{tm.overview}</p>}
          {trailer && <a href={`https://www.youtube.com/watch?v=${trailer.key}`} target="_blank" rel="noreferrer" className={buttonVariants({ variant: "outline" })}>▶ Trailer</a>}
        </div>
      </section>

      <div className="grid gap-6 lg:grid-cols-[1fr_1.4fr]">
        <div className="space-y-6 lg:self-start">
          <Card>
            <CardContent className="space-y-4">
              <ChanceMeter chance={chance} label="Will it make money?" />
              <Link to={`/build?upcoming=${u.id}`} className={buttonVariants({ className: "w-full" })}>What if? Change it in Build a movie</Link>
            </CardContent>
          </Card>
          {w && (
            <Card>
              <CardContent className="space-y-3">
                <ChanceMeter chance={w.p_worth} label="Will people like it?" cuts={WORTH_CUTS} words={WORTH_WORDS} />
                {look && <p className="text-sm font-medium">{look.label}</p>}
                <p className="text-xs text-muted-foreground">
                  "Liked" means critics and audiences both score it 60% or higher on Rotten Tomatoes. This comes from our side study, a separate model trained on
                  wide releases from 2000–2019. It's less accurate than the money model (test AUC 0.755 vs. 0.828). Reviews land on opening weekend, so you'll know soon.
                </p>
                {notWide(w.expected_wide) && <p className="text-xs text-amber-400">Not expected to open wide{w.release_pattern ? ` (${w.release_pattern})` : ""}. The model only learned from wide releases, so treat this one loosely.</p>}
              </CardContent>
            </Card>
          )}
        </div>

        <Card>
          <CardContent className="space-y-4">
            <div>
              <h2 className="font-heading text-3xl leading-none">What's driving the score</h2>
              <p className="text-xs text-muted-foreground">Each factor compared with a typical film from 2000–2023. Longer bars move the chance more.</p>
            </div>
            <ScoreDrivers x={x} values={values} />
          </CardContent>
        </Card>
      </div>

      <Card>
        <CardContent className="space-y-4">
          <h2 className="font-heading text-3xl leading-none">The details</h2>
          <div className="grid grid-cols-2 gap-4 sm:grid-cols-3 lg:grid-cols-4">
            <Fact label="Director" value={u.director ?? "?"} />
            <Fact label="Director's record" value={track(x.director_prior_films, x.director_prior_hit_rate)} />
            <Fact label="Production companies" value={u.companies ?? "?"} />
            <Fact label="Studios' record" value={track(x.company_prior_films, x.company_prior_hit_rate)} />
            <Fact label="Budget" value={budget} expected={ex.fin_budget} />
            <Fact label="Runtime" value={`${x.runtime_min ?? "?"} min`} expected={ex.runtime_min} />
            <Fact label="Rating" value={x.mpaa_rating ?? "?"} expected={ex.mpaa_rating} />
            <Fact label="Genre" value={genre} />
            <Fact label="Distributor" value={`${u.distributor ?? "?"} (${x.distributor_group})`} />
            <Fact label="Sequel" value={x.sequel ? "Yes" : "No"} />
            <Fact label="Major studio producing" value={x.major_producer ? "Yes" : "No"} />
            <Fact label="Origin" value={x.origin_group ?? "?"} />
            {w && <Fact label="Kind of story" value={w.creative_type} expected />}
            {w && <Fact label="Source" value={w.source_group} expected />}
            {w && critic && <Fact label="Director with critics" value={critic} />}
          </div>
          <p className="text-xs text-muted-foreground">"Expected" means our best guess before release, from trade reports and similar films.</p>
        </CardContent>
      </Card>
    </div>
  )
}
