// Homepage charts about the model, numbers from the v8 briefing deck (deck/A10_Briefing_v8.pptx):
// odds ratios (A10-master §4f, training years 2000-15), drop-one ablation (Sorensen-A10 §6d, CV 2000-15),
// and winners caught per year, model vs. the simple rule (A10-master §5b, frozen model, top 20% each year).
// Plain HTML bars (no chart library) so the homepage stays light. Colors match the other charts
// (validated with the dataviz palette checker against the dark surface).
const UP = "#1fa35a"
const DOWN = "#6a84d4"

/** Odds of being a winner, all else equal. 2x doubles the odds, 0.5x halves them. */
const ODDS: [string, number][] = [
  ["Horror (vs. drama)", 2.7], ["Documentary (vs. drama)", 2.6], ["Rated G (vs. PG-13)", 2.2], ["Animation (vs. drama)", 2.0],
  ["Comedy (vs. drama)", 1.5], ["Opens Wednesday (vs. Friday)", 1.5], ["A major studio producing", 1.4], ["Sequel", 1.3],
  ["Studio's past hit rate, higher", 1.3], ["More same-rating competition", 0.79], ["Rated R (vs. PG-13)", 0.58],
  ["Non-US film", 0.45], ["Bigger budget", 0.43], ["Specialty distributor (vs. major)", 0.35],
]

export function OddsChart() {
  const span = Math.log(3.2) // axis runs 1/3.2x to 3.2x, 1x in the middle
  return (
    <figure className="space-y-2">
      <div className="flex justify-between text-[11px] text-muted-foreground"><span>◀ lowers the odds</span><span>raises the odds ▶</span></div>
      <ul className="space-y-1.5">
        {ODDS.map(([label, v]) => {
          const w = (Math.abs(Math.log(v)) / span) * 50
          const up = v >= 1
          return (
            <li key={label} className="grid grid-cols-[minmax(0,11rem)_1fr] items-center gap-3 text-sm sm:grid-cols-[minmax(0,15rem)_1fr]">
              <span className="truncate text-muted-foreground" title={label}>{label}</span>
              <div className="relative h-5">
                <div className="absolute inset-y-0 left-1/2 w-px bg-foreground/30" />
                <div className="absolute inset-y-0.5 rounded-sm" style={{ background: up ? UP : DOWN, width: `${w}%`, left: up ? "50%" : `${50 - w}%` }} />
                <span className="absolute inset-y-0 flex items-center text-xs tabular-nums" style={up ? { left: `calc(${50 + w}% + 6px)` } : { right: `calc(${50 + w}% + 6px)` }}>{v}×</span>
              </div>
            </li>
          )
        })}
      </ul>
      <figcaption className="text-xs text-muted-foreground">
        Odds of being a winner, all else equal. 2× doubles the odds; 0.5× halves them. "Bigger", "higher" and "more" mean one standard step up.
      </figcaption>
    </figure>
  )
}

/** How much the model's accuracy (AUC) drops when one input is taken out. */
const DROP: [string, number][] = [
  ["Budget", 0.026], ["Distributor type", 0.016], ["MPA rating", 0.010], ["Sequel", 0.008], ["Studio's track record", 0.005],
  ["Origin (US / foreign)", 0.004], ["Major studio producing", 0.004], ["Runtime", 0.003], ["Same-rating competition", 0.003],
  ["Genre", 0.002], ["Director's track record", 0.001], ["Opening day", 0.0],
]

export function DropChart() {
  const max = DROP[0][1]
  return (
    <figure className="space-y-2">
      <ul className="space-y-1.5">
        {DROP.map(([label, v], i) => (
          <li key={label} className="grid grid-cols-[minmax(0,11rem)_1fr] items-center gap-3 text-sm sm:grid-cols-[minmax(0,15rem)_1fr]">
            <span className="truncate text-muted-foreground">{label}</span>
            <div className="flex h-5 items-center gap-2">
              <div className="h-4 rounded-sm" style={{ width: `${(v / max) * 85}%`, minWidth: v ? 3 : 0, background: i < 5 ? UP : DOWN }} />
              <span className="text-xs tabular-nums text-muted-foreground">{v ? v.toFixed(3) : "0"}</span>
            </div>
          </li>
        ))}
      </ul>
      <figcaption className="text-xs text-muted-foreground">
        Accuracy (AUC) lost when each input is left out. Five inputs (green) carry the model; no single one is essential.
      </figcaption>
    </figure>
  )
}

/** Share of all winners in the top 20% picks, each year: simple rule vs. model. */
const YEARS: [number, number, number][] = [
  [2016, 29, 51], [2017, 31, 48], [2018, 35, 42], [2019, 32, 38], [2020, 27, 36], [2021, 33, 67], [2022, 29, 50], [2023, 23, 31],
]

export function YearsChart() {
  return (
    <figure className="space-y-2">
      <div className="flex gap-4 text-xs">
        <span className="flex items-center gap-1.5"><span className="size-2.5 rounded-sm" style={{ background: UP }} />Model</span>
        <span className="flex items-center gap-1.5"><span className="size-2.5 rounded-sm" style={{ background: DOWN }} />Simple rule (genre × budget)</span>
      </div>
      <ul className="space-y-2">
        {YEARS.map(([y, rule, model]) => (
          <li key={y} className="grid grid-cols-[3.5rem_1fr] items-center gap-3 text-sm">
            <span className="tabular-nums text-muted-foreground">{y}{y >= 2020 && <span className="block text-[10px]">COVID+</span>}</span>
            <div className="space-y-0.5">
              {([[model, UP], [rule, DOWN]] as const).map(([v, c], k) => (
                <div key={k} className="flex items-center gap-2">
                  <div className="h-3 rounded-sm" style={{ width: `${v * 1.2}%`, background: c }} />
                  <span className="text-xs tabular-nums text-muted-foreground">{v}%</span>
                </div>
              ))}
            </div>
          </li>
        ))}
      </ul>
      <figcaption className="text-xs text-muted-foreground">
        Share of each year's winners that landed in the top 20% of picks. 2016–19 is the one-time test; 2020–23 is the COVID stress test.
      </figcaption>
    </figure>
  )
}
