import { money } from "@/lib/format"

// Rough industry rule of thumb for the studio's share of ticket sales (the rest stays with theaters).
const US_KEEP = 0.5
const INTL_KEEP = 0.4
// Marketing estimate: half the budget, but at least $20M for a wide release (a national campaign costs that much even
// for a cheap film). US gross of $10M+ stands in for "wide release"; small releases just get half the budget.
const MKT_SHARE = 0.5
const MKT_FLOOR = 20e6
const WIDE_GROSS = 10e6

const amt = (v: number) => (v < 0 ? `−${money(-v)}` : money(v))

function Line({ label, value, note, strong, tone }: { label: string; value: number; note?: string; strong?: boolean; tone?: string }) {
  return (
    <div className={`flex items-baseline justify-between gap-4 py-1 ${strong ? "font-medium" : ""}`}>
      <span>{label}{note && <span className="ml-1 text-xs text-muted-foreground">{note}</span>}</span>
      <span className={`tabular-nums ${tone ?? ""}`}>{amt(value)}</span>
    </div>
  )
}

/** Box office to rough studio result, shown as a balance sheet. Nothing hidden; every assumption is on its own line. */
export function BalanceSheet({ budget, us, world }: { budget: number; us: number; world?: number }) {
  const intl = world != null ? world - us : null
  const usTheaters = -us * (1 - US_KEEP)
  const intlTheaters = intl != null ? -intl * (1 - INTL_KEEP) : 0
  const studio = us + (intl ?? 0) + usTheaters + intlTheaters
  const floor = us >= WIDE_GROSS
  const marketing = floor ? Math.max(budget * MKT_SHARE, MKT_FLOOR) : budget * MKT_SHARE
  const left = studio - budget - marketing
  return (
    <div className="max-w-md text-sm">
      <div className="mb-1 text-xs uppercase tracking-wide text-muted-foreground">Follow the money</div>
      <Line label="US ticket sales" value={us} />
      {intl != null && <Line label="International ticket sales" value={intl} />}
      <Line label="Theaters keep, US" note={`about ${Math.round((1 - US_KEEP) * 100)}%`} value={usTheaters} tone="text-muted-foreground" />
      {intl != null && <Line label="Theaters keep, international" note={`about ${Math.round((1 - INTL_KEEP) * 100)}%`} value={intlTheaters} tone="text-muted-foreground" />}
      <div className="border-t" />
      <Line label="Studio's share" value={studio} strong />
      <Line label="Production budget" value={-budget} tone="text-muted-foreground" />
      <Line label="Marketing" note={floor ? "estimated: half the budget, at least $20M" : "estimated: half the budget"} value={-marketing} tone="text-muted-foreground" />
      <div className="border-t-2 border-foreground/40" />
      <div className="flex items-baseline justify-between gap-4 pt-1">
        <span className="font-medium">Rough profit</span>
        <span className={`font-heading text-4xl leading-none tabular-nums ${left >= 0 ? "text-[var(--signal-green)]" : "text-[var(--signal-red)]"}`}>
          {left >= 0 ? "+" : ""}{amt(left)}
        </span>
      </div>
      <p className="mt-2 text-xs text-muted-foreground">
        Rough math. Theater splits vary by film and week, and real marketing spend varies a lot. Home video and streaming aren't included.
        {intl == null && " No reliable worldwide total for this film, so it's US only."} The winner label above uses US box office only.
      </p>
    </div>
  )
}
