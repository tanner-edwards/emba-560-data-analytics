import { useState, type ReactNode } from "react"
import { Bar, BarChart, CartesianGrid, Cell, ReferenceLine, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts"
import { Card, CardContent } from "@/components/ui/card"
import { pct, times } from "@/lib/format"

// Same colors as the other charts (validated with the dataviz palette checker against the dark surface).
const WINNER = "#1fa35a"
const OTHER = "#6a84d4"
const GRID = "oklch(1 0 0 / 8%)"
const AXIS = { stroke: "oklch(1 0 0 / 25%)", tick: { fill: "oklch(0.7 0.01 260)", fontSize: 11 } }

// Return bins: equal widths on a log scale, 4 per doubling, anchored so one edge is exactly the 1.25× winner line.
// Edges run from 1.25 / 2^6 (~0.02×) to 1.25 × 2^5 (40×); the first and last bins catch everything beyond.
const PER_DOUBLING = 4
const EDGES = Array.from({ length: 11 * PER_DOUBLING + 1 }, (_, k) => 1.25 * 2 ** ((k - 6 * PER_DOUBLING) / PER_DOUBLING))
const WIN_BIN = 6 * PER_DOUBLING + 1 // first bin at or above 1.25×
const fmtX = (v: number) => `${v >= 10 ? v.toFixed(0) : v >= 1 ? v.toFixed(1).replace(/\.0$/, "") : v >= 0.1 ? v.toFixed(2) : v.toFixed(3)}×`
const BIN_LABELS = [`under ${fmtX(EDGES[0])}`, ...EDGES.slice(0, -1).map((e, i) => `${fmtX(e)}–${fmtX(EDGES[i + 1])}`), `${fmtX(EDGES[EDGES.length - 1])}+`]
type Scale = { edges: number[]; labels: string[]; ticks: string[]; winBin: number }
const binIn = (edges: number[], m: number) => edges.filter((e) => m >= e).length
// Linear scale: 0.25× steps from 0 to 10× (1.25× is an edge), then one 10×+ bin.
const LIN_EDGES = Array.from({ length: 41 }, (_, k) => k * 0.25).slice(1)
const LINEAR: Scale = {
  edges: LIN_EDGES,
  labels: [`0–0.25×`, ...LIN_EDGES.slice(0, -1).map((e, i) => `${fmtX(e)}–${fmtX(LIN_EDGES[i + 1])}`), "10×+"],
  ticks: [],
  winBin: 5,
}
LINEAR.ticks = LINEAR.labels.filter((_, i) => i % 4 === 0)
// Axis ticks: one per doubling, on the bins that start at 1.25× × 2^k (so 1.25× itself is a tick)
const TICKS = BIN_LABELS.filter((_, i) => i >= 1 && i <= EDGES.length - 1 && (i - 1) % PER_DOUBLING === 0 && EDGES[i - 1] >= 0.07)
const tickText = (label: string) => label.split("–")[0].replace(/^under /, "")
const LOG: Scale = { edges: EDGES, labels: BIN_LABELS, ticks: TICKS, winBin: WIN_BIN }

function Tip({ children }: { children: ReactNode }) {
  return <div className="rounded-md border bg-popover px-3 py-2 text-xs text-popover-foreground shadow-md">{children}</div>
}

/** Histogram of US returns (gross ÷ budget), winners in green, with a log / linear toggle. Used on Explore and collection pages. */
export function ReturnHistogram({ mults, title = "How films actually did" }: { mults: number[]; title?: string }) {
  const [logBins, setLogBins] = useState(true)
  const sorted = [...mults].sort((a, b) => a - b)
  const median = sorted.length ? sorted[Math.floor(sorted.length / 2)] : undefined
  const mean = sorted.length ? sorted.reduce((a, m) => a + m, 0) / sorted.length : undefined
  const under1 = sorted.length ? sorted.filter((m) => m < 1).length / sorted.length : 0
  const sc = logBins ? LOG : LINEAR
  const binOf = (m: number) => binIn(sc.edges, m)
  const bins = sc.labels.map((label, i) => ({ label, i, n: 0, share: 0, winner: i >= sc.winBin }))
  for (const m of sorted) bins[binOf(m)].n++
  for (const b of bins) b.share = sorted.length ? b.n / sorted.length : 0

  return (
    <Card>
      <CardContent className="space-y-3">
        <div>
          <h2 className="font-heading text-3xl leading-none">{title}</h2>
          <p className="text-xs text-muted-foreground">{logBins ? "Share of films at each return, on a log scale so the shape isn't squashed by the few huge hits. Hover a bar for its range."
            : "Share of films at each return, in equal 0.25× steps. The few huge hits stretch the tail far to the right."}</p>
        </div>
        <div className="flex flex-wrap items-center gap-x-5 gap-y-2 text-xs">
          <span className="flex items-center gap-1.5"><span className="size-2.5 rounded-sm" style={{ background: WINNER }} />Winner (1.25×+)</span>
          <span className="flex items-center gap-1.5"><span className="size-2.5 rounded-sm" style={{ background: OTHER }} />Not a winner</span>
          <span className="text-muted-foreground">Median <b className="text-foreground">{times(median)}</b> · Mean <b className="text-foreground">{times(mean)}</b> · <b className="text-foreground">{pct(under1)}</b> didn't earn their budget back</span>
          <div className="ml-auto flex overflow-hidden rounded-md border">
            {([["Log scale", true], ["Linear", false]] as const).map(([l, v]) => (
              <button key={l} onClick={() => setLogBins(v)} className={`px-3 py-1 ${logBins === v ? "bg-primary text-primary-foreground" : "text-muted-foreground"}`}>{l}</button>
            ))}
          </div>
        </div>
        <div className="h-64">
          <ResponsiveContainer>
            <BarChart data={bins} margin={{ top: 16, right: 8, bottom: 0, left: 0 }} barCategoryGap={1}>
              <CartesianGrid stroke={GRID} vertical={false} />
              <XAxis dataKey="label" {...AXIS} ticks={sc.ticks} tickFormatter={tickText} interval={0} height={24} />
              <YAxis tickFormatter={(v) => pct(v)} width={40} {...AXIS} />
              {median != null && <ReferenceLine x={sc.labels[binOf(median)]} stroke="oklch(1 0 0 / 0%)" label={{ value: "▼ median", position: "top", fill: "oklch(0.8 0.01 260)", fontSize: 11 }} />}
              {mean != null && binOf(mean) !== binOf(median ?? -1) && <ReferenceLine x={sc.labels[binOf(mean)]} stroke="oklch(1 0 0 / 0%)" label={{ value: "▼ mean", position: "top", fill: "oklch(0.8 0.01 260)", fontSize: 11 }} />}
              <Tooltip cursor={{ fill: "oklch(1 0 0 / 5%)" }} content={({ payload }) => {
                const b = payload?.[0]?.payload as (typeof bins)[number] | undefined
                return b ? <Tip><b>{b.label}</b><br />{b.n.toLocaleString()} films ({pct(b.share)})</Tip> : null
              }} />
              <Bar dataKey="share" radius={[2, 2, 0, 0]} isAnimationActive={false}>
                {bins.map((b) => <Cell key={b.label} fill={b.winner ? WINNER : OTHER} />)}
              </Bar>
            </BarChart>
          </ResponsiveContainer>
        </div>
      </CardContent>
    </Card>
  )
}
