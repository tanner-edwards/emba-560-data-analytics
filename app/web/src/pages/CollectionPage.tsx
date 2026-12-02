import { useEffect, useState, type ReactNode } from "react"
import { Link, useNavigate, useParams } from "react-router-dom"
import { Bar, BarChart, CartesianGrid, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts"
import { Poster } from "@/components/PosterRow"
import { ReturnHistogram } from "@/components/ReturnHistogram"
import { Card, CardContent } from "@/components/ui/card"
import { loadCollections, type ChartRow, type Collections, type Entry, type Franchise } from "@/lib/collections"
import type { Film } from "@/lib/data"
import { money, pct, times } from "@/lib/format"
import { img } from "@/lib/tmdb"
import { useData } from "@/lib/useData"

// Chart colors, validated with the dataviz palette checker against the dark surface.
const BUDGET = "#6a84d4", GROSS = "#1fa35a", CRITICS = "#c4862a", AUDIENCES = "#a070dc"
const GRID = "oklch(1 0 0 / 8%)"
const AXIS = { stroke: "oklch(1 0 0 / 25%)", tick: { fill: "oklch(0.7 0.01 260)", fontSize: 11 } }

const backTo = (to: string, label: string) => <Link to={to} className="inline-flex items-center gap-1 text-sm text-muted-foreground hover:text-foreground">← {label}</Link>

function Tip({ children }: { children: ReactNode }) {
  return <div className="rounded-md border bg-popover px-3 py-2 text-xs text-popover-foreground shadow-md">{children}</div>
}

/** The hook: the headline number big; anything after " · " (like the US gross) beside it, a size down. */
function Hook({ text }: { text: string }) {
  const [main, ...rest] = text.split(" · ")
  return (
    <div className="flex flex-wrap items-baseline gap-x-2 leading-none">
      <span className="font-heading text-2xl text-primary">{main}</span>
      {rest.length > 0 && <span className="font-heading text-lg text-foreground">{rest.join(" · ")}</span>}
    </div>
  )
}

/** One film as a story card: rank, poster, title, the hook in big type, one supporting line. */
function StoryCard({ film, rank, hook, support }: { film: Film; rank?: number; hook: string; support: string }) {
  const body = (
    <Card className="h-full py-0 transition hover:ring-2 hover:ring-primary">
      <CardContent className="flex gap-4 p-3">
        {film.poster ? <img src={img(film.poster, "w185")} alt="" loading="lazy" className="aspect-[2/3] w-20 shrink-0 rounded-md object-cover" />
          : <div className="aspect-[2/3] w-20 shrink-0 rounded-md bg-muted" />}
        <div className="min-w-0 flex-1 space-y-1">
          <div className="flex items-baseline gap-2">
            {rank != null && <span className="font-heading text-xl leading-none text-muted-foreground">{rank}</span>}
            <span className="truncate text-sm font-medium">{film.title} <span className="font-normal text-muted-foreground">{film.year}</span></span>
          </div>
          <Hook text={hook} />
          {support && <div className="text-sm font-medium text-foreground/85">{support}</div>}
        </div>
      </CardContent>
    </Card>
  )
  return film.id ? <Link to={`/movie/${film.id}`} className="block">{body}</Link> : body
}

function Cards({ films, ranked }: { films: Entry[]; ranked: boolean }) {
  const { films: all } = useData()
  const byUid = new Map(all.map((f) => [f.uid, f]))
  return (
    <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
      {films.map(([uid, hook, support], i) => {
        const f = byUid.get(uid)
        return f ? <StoryCard key={uid} film={f} rank={ranked ? i + 1 : undefined} hook={hook} support={support} /> : null
      })}
    </div>
  )
}

function Stat({ label, value, hint }: { label: string; value: ReactNode; hint?: ReactNode }) {
  return (
    <div className="min-w-0">
      <div className="text-xs text-muted-foreground">{label}</div>
      <div className="font-heading text-4xl leading-none tabular-nums">{value}</div>
      {hint && <div className="truncate text-xs text-muted-foreground">{hint}</div>}
    </div>
  )
}

/** Shorten long titles for the x-axis: drop the franchise prefix before a colon. */
const short = (t: string) => (t.includes(":") ? t.split(":").slice(1).join(":").trim() : t).slice(0, 18)

type Row = { uid: string; label: string; t: string; year: number; budget: number; gross: number; mult: number; critics: number | null; audiences: number | null }
const toRows = (chart: ChartRow[]): Row[] => chart.map(([uid, t, year, budget, gross, mult, critics, audiences]) => ({ uid, label: short(t), t, year, budget, gross, mult, critics, audiences }))

/** Budget vs. US box office bars per film (paired), shared by franchise and collection pages. */
function BudgetChart({ rows, note }: { rows: Row[]; note: string }) {
  const { films } = useData()
  const navigate = useNavigate()
  const open = (uid: string) => { const id = films.find((x) => x.uid === uid)?.id; if (id) navigate(`/movie/${id}`) }
  return (
    <Card>
      <CardContent className="space-y-3">
        <div>
          <h2 className="font-heading text-3xl leading-none">Budget vs. US box office</h2>
          <div className="flex gap-4 text-xs text-muted-foreground">
            <span className="flex items-center gap-1.5"><span className="size-2.5 rounded-sm" style={{ background: BUDGET }} />Budget</span>
            <span className="flex items-center gap-1.5"><span className="size-2.5 rounded-sm" style={{ background: GROSS }} />US box office</span>
            <span>{note}</span>
          </div>
        </div>
        <div className="h-72">
          <ResponsiveContainer>
            <BarChart data={rows} margin={{ top: 8, right: 8, bottom: 0, left: 0 }} barGap={2} barCategoryGap="20%">
              <CartesianGrid stroke={GRID} vertical={false} />
              <XAxis dataKey="label" {...AXIS} interval={0} angle={rows.length > 6 ? -35 : 0} textAnchor={rows.length > 6 ? "end" : "middle"} height={rows.length > 6 ? 70 : 30} />
              <YAxis tickFormatter={(v) => money(v)} width={56} {...AXIS} />
              <Tooltip cursor={{ fill: "oklch(1 0 0 / 5%)" }} content={({ payload }) => {
                const r = payload?.[0]?.payload as (typeof rows)[number] | undefined
                return r ? <Tip><b>{r.t}</b> ({r.year})<br />Budget {money(r.budget)} · US {money(r.gross)}<br />Return {times(r.mult)}</Tip> : null
              }} />
              <Bar dataKey="budget" fill={BUDGET} radius={[4, 4, 0, 0]} isAnimationActive={false} cursor="pointer" onClick={(d) => open(d.uid)} />
              <Bar dataKey="gross" fill={GROSS} radius={[4, 4, 0, 0]} isAnimationActive={false} cursor="pointer" onClick={(d) => open(d.uid)} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </CardContent>
    </Card>
  )
}

/** Return histogram for every film in a list that has a US return. */
function CollectionHistogram({ films }: { films: Entry[] }) {
  const { films: all } = useData()
  const byUid = new Map(all.map((f) => [f.uid, f]))
  const mults = films.map(([uid]) => byUid.get(uid)?.mult).filter((m): m is number => m != null)
  return mults.length > 1 ? <ReturnHistogram mults={mults} title="How the films did" /> : null
}

/** Numbers about the whole collection. */
function StatStrip({ children }: { children: ReactNode }) {
  return <Card><CardContent className="grid grid-cols-2 gap-5 sm:grid-cols-3 lg:grid-cols-6">{children}</CardContent></Card>
}

function FranchiseView({ f }: { f: Franchise }) {
  const { films } = useData()
  const title = (uid: string) => films.find((x) => x.uid === uid)?.title ?? ""
  const rows = toRows(f.chart)
  const best = rows.find((r) => r.uid === f.best)!, worst = rows.find((r) => r.uid === f.worst)!
  const hasReviews = rows.some((r) => r.critics != null || r.audiences != null)

  return (
    <div className="space-y-6">
      {backTo("/collection/franchises", "Franchises")}
      <div>
        <h1 className="font-heading text-5xl leading-none">{f.name}</h1>
        <p className="text-sm text-muted-foreground">{f.n} films in our data, {rows[0].year}–{rows[rows.length - 1].year}. US box office.</p>
      </div>

      <StatStrip>
          <Stat label="Spent" value={money(f.budget)} hint="total budget" />
          <Stat label="Earned" value={money(f.gross)} hint="total US box office" />
          <Stat label="Return" value={times(f.gross / f.budget)} hint="earned ÷ spent" />
          <Stat label="Winners" value={`${f.wins} of ${f.n}`} hint={`${pct(f.win_rate)} hit 1.25×`} />
          <Stat label="Best" value={times(best.mult)} hint={title(best.uid)} />
          <Stat label="Worst" value={times(worst.mult)} hint={title(worst.uid)} />
      </StatStrip>

      {f.n >= 10 && <ReturnHistogram mults={rows.map((r) => r.mult)} title="How the films did" />}
      <BudgetChart rows={rows} note="In release order. Tap a film to open it." />

      {hasReviews && (
        <Card>
          <CardContent className="space-y-3">
            <div>
              <h2 className="font-heading text-3xl leading-none">What critics and audiences thought</h2>
              <div className="flex gap-4 text-xs text-muted-foreground">
                <span className="flex items-center gap-1.5"><span className="h-0.5 w-3" style={{ background: CRITICS }} />Critics</span>
                <span className="flex items-center gap-1.5"><span className="h-0.5 w-3" style={{ background: AUDIENCES }} />Audiences</span>
                <span>Rotten Tomatoes, % positive</span>
              </div>
            </div>
            <div className="h-56">
              <ResponsiveContainer>
                <LineChart data={rows} margin={{ top: 8, right: 12, bottom: 0, left: 0 }}>
                  <CartesianGrid stroke={GRID} vertical={false} />
                  <XAxis dataKey="label" {...AXIS} interval={0} angle={rows.length > 6 ? -35 : 0} textAnchor={rows.length > 6 ? "end" : "middle"} height={rows.length > 6 ? 70 : 30} />
                  <YAxis domain={[0, 100]} tickFormatter={(v) => `${v}%`} width={40} {...AXIS} />
                  <Tooltip content={({ payload }) => {
                    const r = payload?.[0]?.payload as (typeof rows)[number] | undefined
                    return r ? <Tip><b>{r.t}</b> ({r.year})<br />Critics {r.critics ?? "—"}% · Audiences {r.audiences ?? "—"}%</Tip> : null
                  }} />
                  <Line dataKey="critics" stroke={CRITICS} strokeWidth={2} dot={{ r: 4 }} connectNulls isAnimationActive={false} />
                  <Line dataKey="audiences" stroke={AUDIENCES} strokeWidth={2} dot={{ r: 4 }} connectNulls isAnimationActive={false} />
                </LineChart>
              </ResponsiveContainer>
            </div>
          </CardContent>
        </Card>
      )}

      <Cards films={f.films} ranked={false} />
    </div>
  )
}

/** /collection/:slug: a list, a franchise, or the franchise index (slug "franchises"). */
export function CollectionPage() {
  const { slug = "" } = useParams()
  const [c, setC] = useState<Collections | null>(null)
  const [err, setErr] = useState<string | null>(null)
  useEffect(() => { loadCollections().then(setC, (e: Error) => setErr(e.message)) }, [])
  if (err) return <p className="text-destructive">{err}</p>
  if (!c) return <p className="text-muted-foreground">Loading…</p>

  if (slug === "franchises") {
    return (
      <div className="space-y-6">
        {backTo("/explore/collections", "Collections")}
        <div>
          <h1 className="font-heading text-5xl leading-none">Franchises</h1>
          <p className="text-sm text-muted-foreground">Every franchise with 3+ films in our data, biggest total US box office first.</p>
        </div>
        <div className="grid grid-cols-3 gap-3 sm:grid-cols-5 lg:grid-cols-7">
          {c.franchises.map((f) => (
            <Link key={f.slug} to={`/collection/${f.slug}`} className="block transition hover:opacity-80">
              <Poster uid={f.cover} bare />
              <div className="text-xs font-medium leading-tight">{f.name}</div>
              <div className="text-[11px] text-muted-foreground">{f.n} films · {times(f.gross / f.budget)} overall</div>
            </Link>
          ))}
        </div>
      </div>
    )
  }

  const fr = c.franchises.find((f) => f.slug === slug)
  if (fr) return <FranchiseView f={fr} />
  const col = c.collections[slug]
  if (!col) return <div className="space-y-4">{backTo("/explore/collections", "Collections")}<p>No collection by that name.</p></div>

  return (
    <div className="space-y-6">
      {backTo("/explore/collections", "Collections")}
      <div className="space-y-1">
        <h1 className="font-heading text-5xl leading-none">{col.title}</h1>
        <p className="text-sm text-muted-foreground">{col.blurb}</p>
        {col.summary && <p className="text-sm font-medium text-primary">{col.summary}</p>}
      </div>
      <StatStrip>
        <Stat label="Films" value={col.stats.n} hint={col.stats.with_money < col.stats.n ? `${col.stats.with_money} with US box office` : "in this list"} />
        <Stat label="Spent" value={money(col.stats.budget)} hint="total budget" />
        <Stat label="Earned" value={money(col.stats.gross)} hint="total US box office" />
        <Stat label="Return" value={times(col.stats.gross / col.stats.budget)} hint={`earned ÷ spent · median ${times(col.stats.median_mult)}`} />
        <Stat label="Winners" value={`${col.stats.wins} of ${col.stats.with_money}`} hint="hit 1.25×" />
        <Stat label="Reviews" value={col.stats.critics != null ? `${Math.round(col.stats.critics)}%` : "—"} hint={col.stats.audiences != null ? `critics avg · audiences ${Math.round(col.stats.audiences)}%` : "critics avg"} />
      </StatStrip>
      <CollectionHistogram films={col.films} />
      {col.chart.length > 1 && <BudgetChart rows={toRows(col.chart)} note={`The first ${col.chart.length} in list order. Tap a film to open it.`} />}
      <Cards films={col.films} ranked />
    </div>
  )
}
