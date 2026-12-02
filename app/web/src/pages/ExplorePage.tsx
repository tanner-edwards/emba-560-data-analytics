import { useMemo, type ReactNode } from "react"
import { Link, useNavigate, useSearchParams } from "react-router-dom"
import {
  Bar, BarChart, CartesianGrid, Cell, Line, LineChart, ReferenceLine, ResponsiveContainer, Scatter, ScatterChart, Tooltip, XAxis, YAxis,
} from "recharts"
import { ExploreTabs } from "@/components/ExploreTabs"
import { ReturnHistogram } from "@/components/ReturnHistogram"
import { Card, CardContent } from "@/components/ui/card"
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"
import { money, pct, times } from "@/lib/format"
import { img } from "@/lib/tmdb"
import { useData } from "@/lib/useData"
import type { Film } from "@/lib/data"
import { WIN } from "@/model/surprise"

// Validated with the dataviz palette checker against the dark surface (both pass CVD and lightness).
const WINNER = "#1fa35a"
const OTHER = "#6a84d4"
const GRID = "oklch(1 0 0 / 8%)"
const AXIS = { stroke: "oklch(1 0 0 / 25%)", tick: { fill: "oklch(0.7 0.01 260)", fontSize: 11 } }

const ERAS: Record<string, [number, number]> = { "All years": [2000, 2023], "2000–09": [2000, 2009], "2010–19": [2010, 2019], "2020–23": [2020, 2023] }

const group = (f: Film) => (f.x.distributor_group === "Blank" || !f.x.distributor_group ? "Other" : f.x.distributor_group)

type Scored = Film & { mult: number; gross: number; winner: boolean }

function Pick({ value, options, onChange }: { value: string; options: string[]; onChange: (v: string) => void }) {
  return (
    <Select value={value} onValueChange={(v) => v != null && onChange(v as string)}>
      <SelectTrigger className="w-full sm:w-44"><SelectValue /></SelectTrigger>
      <SelectContent>{options.map((o) => <SelectItem key={o} value={o}>{o}</SelectItem>)}</SelectContent>
    </Select>
  )
}

function Panel({ title, note, children }: { title: string; note?: string; children: ReactNode }) {
  return (
    <Card>
      <CardContent className="space-y-3">
        <div>
          <h2 className="font-heading text-3xl leading-none">{title}</h2>
          {note && <p className="text-xs text-muted-foreground">{note}</p>}
        </div>
        {children}
      </CardContent>
    </Card>
  )
}

function Tip({ children }: { children: ReactNode }) {
  return <div className="rounded-md border bg-popover px-3 py-2 text-xs text-popover-foreground shadow-md">{children}</div>
}

/** Winner rate for each key, with the film count (small groups are dropped). */
function rates(films: Scored[], key: (f: Scored) => string | number | undefined, minN = 30) {
  const m = new Map<string | number, { n: number; w: number }>()
  for (const f of films) {
    const k = key(f)
    if (k == null) continue
    const r = m.get(k) ?? { n: 0, w: 0 }
    r.n++; if (f.winner) r.w++
    m.set(k, r)
  }
  return [...m].filter(([, r]) => r.n >= minN).map(([k, r]) => ({ key: k, n: r.n, rate: r.w / r.n }))
}

function Board({ title, note, films, value, more }: { title: string; note: string; films: Scored[]; value: (f: Scored) => ReactNode; more: string }) {
  return (
    <Panel title={title} note={note}>
      <ol className="space-y-2">
        {films.map((f, i) => (
          <li key={f.uid}>
            <Link to={f.id ? `/movie/${f.id}` : "#"} className="flex items-center gap-3 rounded-md p-1 hover:bg-muted">
              <span className="w-4 text-right text-xs text-muted-foreground tabular-nums">{i + 1}</span>
              {f.poster ? <img src={img(f.poster, "w185")} alt="" className="h-12 w-8 rounded object-cover" /> : <div className="h-12 w-8 rounded bg-muted" />}
              <span className="min-w-0 flex-1">
                <span className="block truncate text-sm font-medium">{f.title}</span>
                <span className="text-xs text-muted-foreground">{f.year} · {money(f.budget)} budget</span>
              </span>
              <span className="text-right text-sm tabular-nums">{value(f)}</span>
            </Link>
          </li>
        ))}
      </ol>
      <Link to={`/collection/${more}`} className="block text-sm text-primary hover:underline">See the full collection →</Link>
    </Panel>
  )
}

export function ExplorePage() {
  const { films, model } = useData()
  const navigate = useNavigate()
  // Filters live in the URL (?genre=Comedy&dist=Major&era=2010–19&y=gross) so Back, refresh and shared links keep them.
  const [params, setParams] = useSearchParams()
  const genre = params.get("genre") ?? "All genres"
  const dist = params.get("dist") ?? "All distributors"
  const era = params.get("era") ?? "All years"
  const yDollars = params.get("y") === "gross"
  const setParam = (k: string, v: string | null) => setParams((p) => {
    const n = new URLSearchParams(p)
    if (v == null) n.delete(k); else n.set(k, v)
    return n
  }, { replace: true, preventScrollReset: true })
  const setGenre = (v: string) => setParam("genre", v === "All genres" ? null : v)
  const setDist = (v: string) => setParam("dist", v === "All distributors" ? null : v)
  const setEra = (v: string) => setParam("era", v === "All years" ? null : v)
  const setYDollars = (v: boolean) => setParam("y", v ? "gross" : null)

  const scored = useMemo(() => films.filter((f): f is Scored => f.inPop && f.mult != null && f.gross != null && f.winner != null && f.budget > 0), [films])
  const genres = useMemo(() => [...model.keep_genres].sort(), [model])

  // Each chart ignores its own filter so you can still compare across that dimension.
  const inEra = (f: Scored) => f.year >= ERAS[era][0] && f.year <= ERAS[era][1]
  const inGenre = (f: Scored) => genre === "All genres" || f.genre === genre
  // Distributors = real studios with 30+ scored films (smaller ones and films with no distributor listed are left out)
  const studios = useMemo(() => {
    const n = new Map<string, number>()
    for (const f of scored) if (f.studio) n.set(f.studio, (n.get(f.studio) ?? 0) + 1)
    return [...n].filter(([, c]) => c >= 30).map(([k]) => k).sort()
  }, [scored])
  const studioGroup = useMemo(() => new Map(scored.filter((f) => f.studio).map((f) => [f.studio!, group(f)])), [scored])
  const inDist = (f: Scored) => dist === "All distributors" || !studios.includes(dist) || f.studio === dist
  const shown = scored.filter((f) => inEra(f) && inGenre(f) && inDist(f))

  const byGenre = rates(scored.filter((f) => inEra(f) && inDist(f)), (f) => f.genre).sort((a, b) => b.rate - a.rate)
  const byDist = rates(scored.filter((f) => inEra(f) && inGenre(f) && f.studio && studios.includes(f.studio)), (f) => f.studio, 10).sort((a, b) => b.rate - a.rate)
  const byYear = rates(scored.filter((f) => inGenre(f) && inDist(f)), (f) => f.year, 5).sort((a, b) => Number(a.key) - Number(b.key))

  const winRate = shown.length ? shown.filter((f) => f.winner).length / shown.length : 0
  const median = [...shown].sort((a, b) => a.mult - b.mult)[Math.floor(shown.length / 2)]?.mult

  const points = shown.map((f) => ({ ...f, y: yDollars ? Math.max(f.gross, 1e4) : Math.max(f.mult, 0.001) }))
  const winners = points.filter((p) => p.winner), others = points.filter((p) => !p.winner)

  const big = (min: number) => shown.filter((f) => f.budget >= min)
  const topWinners = [...shown].sort((a, b) => b.mult - a.mult).slice(0, 8)
  // Wide releases only: films with a token US run (streaming, foreign) would crowd the list at 0.0×.
  const flops = [...big(50e6).filter((f) => f.gross >= 10e6)].sort((a, b) => a.mult - b.mult).slice(0, 8)
  const surprises = shown.filter((f) => f.chanceSrc === "oof" && f.budget >= 5e6).sort((a, b) => b.mult * (1 - b.chance) - a.mult * (1 - a.chance)).slice(0, 8)

  return (
    <div className="space-y-6">
      <ExploreTabs />
      <div>
        <h1 className="font-heading text-5xl leading-none">Explore the data</h1>
        <p className="max-w-2xl text-muted-foreground">
          {scored.length.toLocaleString()} films released in the US, 2000–2023. A winner made at least {WIN}× its budget at the US box office.
        </p>
      </div>

      <div className="flex flex-col gap-2 sm:flex-row">
        <Pick value={genre} options={["All genres", ...genres]} onChange={setGenre} />
        <Pick value={dist} options={["All distributors", ...studios]} onChange={setDist} />
        <Pick value={era} options={Object.keys(ERAS)} onChange={setEra} />
      </div>

      <div className="grid grid-cols-3 gap-3">
        {[["Films", shown.length.toLocaleString()], ["Winners", pct(winRate)], ["Typical return", times(median)]].map(([l, v]) => (
          <Card key={l}><CardContent><div className="text-xs text-muted-foreground">{l}</div><div className="font-heading text-4xl leading-none tabular-nums">{v}</div></CardContent></Card>
        ))}
      </div>

      <ReturnHistogram mults={shown.map((f) => f.mult)} />

      <Panel title="Budget vs. what it made" note="Each dot is a film. Both axes are log scale. Tap a dot to open the movie.">
        <div className="flex flex-wrap items-center justify-between gap-2 text-xs">
          <div className="flex gap-4">
            <span className="flex items-center gap-1.5"><span className="size-2.5 rounded-full" style={{ background: WINNER }} />Winner</span>
            <span className="flex items-center gap-1.5"><span className="size-2.5 rounded-full" style={{ background: OTHER }} />Not a winner</span>
          </div>
          <div className="flex overflow-hidden rounded-md border">
            {[["Return (×)", false], ["US gross ($)", true]].map(([l, v]) => (
              <button key={String(l)} onClick={() => setYDollars(v as boolean)} className={`px-3 py-1 ${yDollars === v ? "bg-primary text-primary-foreground" : "text-muted-foreground"}`}>{l}</button>
            ))}
          </div>
        </div>
        <div className="h-80 sm:h-[420px]">
          <ResponsiveContainer>
            <ScatterChart margin={{ top: 8, right: 8, bottom: 8, left: 0 }}>
              <CartesianGrid stroke={GRID} />
              <XAxis type="number" dataKey="budget" name="Budget" scale="log" domain={[1e5, 5e8]} allowDataOverflow tickFormatter={(v) => money(v)} ticks={[1e5, 1e6, 1e7, 1e8, 5e8]} {...AXIS} />
              <YAxis type="number" dataKey="y" scale="log" allowDataOverflow width={52} {...AXIS}
                domain={yDollars ? [1e4, 1e9] : [0.001, 100]}
                ticks={yDollars ? [1e4, 1e5, 1e6, 1e7, 1e8, 1e9] : [0.01, 0.1, 1, 10, 100]}
                tickFormatter={(v) => (yDollars ? money(v) : `${v}×`)} />
              {!yDollars && <ReferenceLine y={WIN} stroke="oklch(1 0 0 / 45%)" strokeDasharray="4 4" label={{ value: `${WIN}× winner line`, fill: "oklch(0.75 0.01 260)", fontSize: 11, position: "insideBottomRight" }} />}
              {yDollars && <ReferenceLine segment={[{ x: 1e5, y: 1.25e5 }, { x: 5e8, y: 6.25e8 }]} stroke="oklch(1 0 0 / 45%)" strokeDasharray="4 4" />}
              <Tooltip cursor={false} content={({ payload }) => {
                const f = payload?.[0]?.payload as Scored | undefined
                return f ? <Tip><b>{f.title}</b> ({f.year})<br />Budget {money(f.budget)} · US {money(f.gross)}<br />Return {times(f.mult)}</Tip> : null
              }} />
              <Scatter data={others} fill={OTHER} fillOpacity={0.55} shape="circle" isAnimationActive={false} onClick={(p) => p.id && navigate(`/movie/${p.id}`)} />
              <Scatter data={winners} fill={WINNER} fillOpacity={0.7} shape="circle" isAnimationActive={false} onClick={(p) => p.id && navigate(`/movie/${p.id}`)} />
            </ScatterChart>
          </ResponsiveContainer>
        </div>
      </Panel>

      <div className="grid gap-6 lg:grid-cols-2">
        <Panel title="Winner rate by genre" note="Genres with at least 30 films. Tap a bar to filter.">
          <div style={{ height: byGenre.length * 26 + 30 }}>
            <ResponsiveContainer>
              <BarChart data={byGenre} layout="vertical" margin={{ top: 0, right: 40, bottom: 0, left: 0 }} barCategoryGap={2}>
                <XAxis type="number" domain={[0, 1]} hide />
                <YAxis type="category" dataKey="key" width={110} axisLine={false} tickLine={false} tick={AXIS.tick} />
                <Tooltip cursor={{ fill: "oklch(1 0 0 / 5%)" }} content={({ payload }) => {
                  const r = payload?.[0]?.payload as { key: string; n: number; rate: number } | undefined
                  return r ? <Tip><b>{r.key}</b><br />{pct(r.rate)} winners of {r.n} films</Tip> : null
                }} />
                <Bar dataKey="rate" radius={[0, 4, 4, 0]} isAnimationActive={false} onClick={(d) => setGenre(genre === d.key ? "All genres" : String(d.key))}
                  label={{ position: "right", fill: "oklch(0.8 0.01 260)", fontSize: 11, formatter: (v: number) => pct(v) }}>
                  {byGenre.map((d) => <Cell key={d.key} fill={WINNER} fillOpacity={genre === "All genres" || genre === d.key ? 1 : 0.35} cursor="pointer" />)}
                </Bar>
              </BarChart>
            </ResponsiveContainer>
          </div>
        </Panel>

        <div className="space-y-6">
          <Panel title="Winner rate by distributor" note="Studios with 30+ films (10+ within your filters). Tap a bar to filter.">
            <div style={{ height: byDist.length * 24 + 20 }}>
              <ResponsiveContainer>
                <BarChart data={byDist} layout="vertical" margin={{ top: 0, right: 40, bottom: 0, left: 0 }} barCategoryGap={4}>
                  <XAxis type="number" domain={[0, 1]} hide />
                  <YAxis type="category" dataKey="key" width={150} interval={0} axisLine={false} tickLine={false} tick={AXIS.tick} />
                  <Tooltip cursor={{ fill: "oklch(1 0 0 / 5%)" }} content={({ payload }) => {
                    const r = payload?.[0]?.payload as { key: string; n: number; rate: number } | undefined
                    return r ? <Tip><b>{r.key}</b> · {studioGroup.get(r.key)}<br />{pct(r.rate)} winners of {r.n} films</Tip> : null
                  }} />
                  <Bar dataKey="rate" radius={[0, 4, 4, 0]} isAnimationActive={false} onClick={(d) => setDist(dist === d.key ? "All distributors" : String(d.key))}
                    label={{ position: "right", fill: "oklch(0.8 0.01 260)", fontSize: 11, formatter: (v: number) => pct(v) }}>
                    {byDist.map((d) => <Cell key={d.key} fill={WINNER} fillOpacity={dist === "All distributors" || dist === d.key ? 1 : 0.35} cursor="pointer" />)}
                  </Bar>
                </BarChart>
              </ResponsiveContainer>
            </div>
          </Panel>

          <Panel title="Winner rate by year">
            <div className="h-48">
              <ResponsiveContainer>
                <LineChart data={byYear} margin={{ top: 8, right: 12, bottom: 0, left: 0 }}>
                  <CartesianGrid stroke={GRID} vertical={false} />
                  <XAxis dataKey="key" {...AXIS} interval="preserveStartEnd" />
                  <YAxis domain={[0, 1]} tickFormatter={(v) => pct(v)} width={40} {...AXIS} />
                  <Tooltip content={({ payload }) => {
                    const r = payload?.[0]?.payload as { key: number; n: number; rate: number } | undefined
                    return r ? <Tip><b>{r.key}</b><br />{pct(r.rate)} winners of {r.n} films</Tip> : null
                  }} />
                  <Line dataKey="rate" stroke={WINNER} strokeWidth={2} dot={false} activeDot={{ r: 5 }} isAnimationActive={false} />
                </LineChart>
              </ResponsiveContainer>
            </div>
          </Panel>
        </div>
      </div>

      <div className="grid gap-6 lg:grid-cols-3">
        <Board title="Biggest winners" note="Highest return on budget, any budget." more="biggest-returns" films={topWinners} value={(f) => <b>{times(f.mult)}</b>} />
        <Board title="Biggest flops" note="Lowest return, budget $50M+, wide US release ($10M+ gross)." more="lowest-returns" films={flops} value={(f) => <><b>{times(f.mult)}</b><div className="text-xs text-muted-foreground">US {money(f.gross)}</div></>} />
        <Board title="Model surprises" note="Big returns the model didn't see coming." more="fooled-the-model" films={surprises} value={(f) => <><b>{times(f.mult)}</b><div className="text-xs text-muted-foreground">model gave {pct(f.chance)}</div></>} />
      </div>
    </div>
  )
}
