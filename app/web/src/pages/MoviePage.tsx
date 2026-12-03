import { useEffect, useState } from "react"
import { Link, useParams } from "react-router-dom"
import { BackButton } from "@/components/BackButton"
import { BalanceSheet } from "@/components/BalanceSheet"
import { ChanceMeter } from "@/components/ChanceMeter"
import { ReturnMeter } from "@/components/ReturnMeter"
import { driverValues, ScoreDrivers } from "@/components/ScoreDrivers"
import { Badge } from "@/components/ui/badge"
import { buttonVariants } from "@/components/ui/button"
import { Card, CardContent } from "@/components/ui/card"
import { Skeleton } from "@/components/ui/skeleton"
import { money } from "@/lib/format"
import { hasTmdbKey, img, movieDetails, type MovieDetails } from "@/lib/tmdb"
import { useData } from "@/lib/useData"
import { inputsFromTmdb, type Prepared } from "@/model/inputs"
import { score, type ModelInputs } from "@/model/score"
import { surprise } from "@/model/surprise"

const TONE = { good: "bg-emerald-600 text-white", bad: "bg-rose-600 text-white", neutral: "bg-zinc-600 text-white" }

/** A Rotten Tomatoes score: big number, a small bar, and a word so it's never color alone. */
function Score({ label, value }: { label: string; value?: number | null }) {
  if (value == null) return null
  const good = value >= 60
  return (
    <div className="w-32">
      <div className="text-xs text-muted-foreground">{label}</div>
      <div className="flex items-baseline gap-2">
        <span className="font-heading text-4xl leading-none tabular-nums">{Math.round(value)}%</span>
        <span className={`text-xs font-medium ${good ? "text-[var(--signal-green)]" : "text-[var(--signal-red)]"}`}>{good ? "liked it" : "didn't"}</span>
      </div>
      <div className="mt-1 h-1.5 rounded-full bg-muted">
        <div className="h-full rounded-full" style={{ width: `${value}%`, background: good ? "var(--signal-green)" : "var(--signal-red)" }} />
      </div>
    </div>
  )
}

/** "What drove the model's score": help/hurt bars vs. a typical film, with a note when the honest chance differs. */
function Drivers({ x, director, honest }: { x: ModelInputs; director?: string; honest?: number }) {
  const { model } = useData()
  const main = score(model, x)
  return (
    <div className="space-y-3">
      <div>
        <h3 className="font-heading text-2xl leading-none">What drove the model's score</h3>
        <p className="text-xs text-muted-foreground">Each factor compared with a typical film from 2000–2023. Longer bars move the chance more.</p>
      </div>
      <ScoreDrivers x={x} values={driverValues(model, x, { director })} />
      {honest != null && Math.abs(main - honest) >= 0.03 && (
        <p className="text-xs text-muted-foreground">
          Breakdown from our main model, which scores this film at {Math.round(main * 100)}%. The {Math.round(honest * 100)}% above comes from a version that never saw it.
        </p>
      )}
    </div>
  )
}

function Stat({ label, value, hint }: { label: string; value: string; hint?: string }) {
  return (
    <div>
      <div className="text-xs text-muted-foreground">{label}</div>
      <div className="font-heading text-2xl font-semibold tabular-nums">{value}</div>
      {hint && <div className="text-xs text-muted-foreground">{hint}</div>}
    </div>
  )
}

export function MoviePage() {
  const id = Number(useParams().id)
  const data = useData()
  const film = data.filmsById.get(id)
  const [tm, setTm] = useState<MovieDetails | null>(null)
  const [prep, setPrep] = useState<Prepared | null>(null)
  const [err, setErr] = useState<string | null>(null)

  useEffect(() => {
    setTm(null); setPrep(null); setErr(null)
    if (!hasTmdbKey) return
    let live = true
    movieDetails(id)
      .then(async (d) => {
        if (!live) return
        setTm(d)
        if (!film) { const p = await inputsFromTmdb(data, d); if (live) setPrep(p) }
      })
      .catch((e: Error) => live && setErr(e.message))
    return () => { live = false }
  }, [id, film, data])

  if (!film && !hasTmdbKey) return <p>That movie isn't in our data, and TMDB search needs an API key (VITE_TMDB_KEY).</p>
  if (err && !film) return <p className="text-destructive">Couldn't load this movie: {err}</p>

  const title = tm?.title ?? film?.title
  const poster = img(tm?.poster_path ?? film?.poster, "w500")
  const year = (tm?.release_date ?? film?.date ?? String(film?.year ?? "")).slice(0, 4)
  const trailer = tm?.videos?.results.find((v) => v.site === "YouTube" && v.type === "Trailer")
  const cast = tm?.credits?.cast.slice(0, 6) ?? []
  const liveChance = prep ? score(data.model, prep.x) : null
  const s = film?.winner != null && film.mult != null ? surprise(data.phrases, film.chance, film.mult, film.uid) : null

  return (
    <div className="space-y-6">
      <BackButton />
      <section className="relative overflow-hidden rounded-2xl border">
        {tm?.backdrop_path && <img src={img(tm.backdrop_path, "w1280")} alt="" className="absolute inset-0 h-full w-full object-cover opacity-25" />}
        <div className="relative flex flex-col gap-6 p-5 sm:flex-row sm:p-8">
          {/* The backdrop replaces the poster; the poster only shows when TMDB has no backdrop (or no key). */}
          {poster && (hasTmdbKey ? tm != null && !tm.backdrop_path : true) && <img src={poster} alt={`${title} poster`} className="w-40 self-start rounded-xl shadow-xl sm:w-56" />}
          <div className="flex-1 space-y-3">
            <h1 className="font-heading text-5xl leading-none sm:text-6xl">{title ?? <Skeleton className="h-9 w-64" />} <span className="font-normal text-muted-foreground">{year}</span></h1>
            {tm?.tagline && <p className="italic text-muted-foreground">{tm.tagline}</p>}
            <div className="flex flex-wrap gap-2">
              {(tm?.genres.map((g) => g.name) ?? film?.genres?.split(", ") ?? []).map((g) => <Badge key={g} variant="outline">{g}</Badge>)}
              {film?.rating && <Badge variant="outline">{film.rating}</Badge>}
            </div>
            {(film?.critics != null || film?.audiences != null) && (
              <div className="flex flex-wrap gap-6">
                <Score label="Critics" value={film?.critics} />
                <Score label="Audiences" value={film?.audiences} />
              </div>
            )}
            {tm?.overview && <p className="max-w-2xl text-sm leading-relaxed">{tm.overview}</p>}
            <div className="flex flex-wrap gap-3 pt-1">
              <Link to={`/build?from=${id}`} className={buttonVariants()}>Open in Build a movie</Link>
              {trailer && <a href={`https://www.youtube.com/watch?v=${trailer.key}`} target="_blank" rel="noreferrer" className={buttonVariants({ variant: "outline" })}>▶ Trailer</a>}
            </div>
          </div>
        </div>
      </section>

      {film && (
        <Card>
          <CardContent className="space-y-6">
            <div className="grid gap-6 sm:grid-cols-2">
              <ChanceMeter chance={film.chance} label={film.chanceSrc === "oof" ? "What the model gave it" : "Model's chance"} />
              {film.mult != null ? <ReturnMeter mult={film.mult} /> : <p className="self-center text-sm text-muted-foreground">No US box office in our data, so we can't say how it actually did.</p>}
            </div>
            <Drivers x={film.x} director={film.director ?? undefined} honest={film.chanceSrc === "oof" ? film.chance : undefined} />
            {s && (
              <div className="flex flex-wrap items-center gap-3">
                <span className={`rounded-full px-3 py-1 text-sm font-medium ${TONE[s.tone]}`}>{s.label}</span>
                <span className="text-lg">{s.phrase}</span>
              </div>
            )}
            {film.gross != null && film.budget > 0
              ? <BalanceSheet budget={film.budget} us={film.gross} world={film.world} />
              : <div className="grid max-w-md grid-cols-2 gap-4"><Stat label="Budget" value={money(film.budget)} /><Stat label="US box office" value={money(film.gross)} /></div>}
            <div className="space-y-2">
              <Badge variant="secondary">In our data</Badge>
              {film.chanceSrc === "oof" && <p className="text-xs text-muted-foreground">Honest prediction: scored by a version of the model that never saw this film.</p>}
            </div>
          </CardContent>
        </Card>
      )}

      {!film && (
        <Card>
          <CardContent className="grid gap-6 sm:grid-cols-[1.2fr_2fr]">
            {liveChance != null ? <ChanceMeter chance={liveChance} /> : <Skeleton className="h-24" />}
            <div className="space-y-3 text-sm">
              <Badge variant="outline">Not in our dataset</Badge>
              <p>This film isn't in our 2000–2023 data, so we built its inputs from TMDB.</p>
              {prep && (
                <ul className="space-y-1 text-muted-foreground">
                  <li>Budget: <span className="text-foreground">{money(prep.x.fin_budget)}</span> ({prep.budgetSource})</li>
                  {Object.entries(prep.expected).filter(([k]) => k !== "rating_overlap_competition").map(([k, why]) => (
                    <li key={k}>Expected {k.replace(/_/g, " ")}: {why}</li>
                  ))}
                  {tm?.revenue ? <li>TMDB worldwide revenue: <span className="text-foreground">{money(tm.revenue)}</span> (not US, so not comparable to our winner line)</li> : null}
                </ul>
              )}
            </div>
            {prep && <div className="sm:col-span-2"><Drivers x={prep.x} director={prep.director.join(", ") || undefined} /></div>}
          </CardContent>
        </Card>
      )}

      {cast.length > 0 && (
        <section>
          <h2 className="mb-3 font-heading text-3xl">Cast <span className="text-sm font-normal text-muted-foreground">(for fun; the model doesn't use cast)</span></h2>
          <div className="grid grid-cols-3 gap-3 sm:grid-cols-6">
            {cast.map((c) => (
              <div key={c.name} className="text-center text-xs">
                {c.profile_path ? <img src={img(c.profile_path, "w185")} alt="" className="mx-auto mb-1 aspect-[2/3] w-full rounded-lg object-cover" /> : <div className="mb-1 aspect-[2/3] rounded-lg bg-muted" />}
                <div className="font-medium">{c.name}</div>
                <div className="text-muted-foreground">{c.character}</div>
              </div>
            ))}
          </div>
        </section>
      )}
    </div>
  )
}
