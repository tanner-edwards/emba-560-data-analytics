import { pct } from "@/lib/format"
import { HIGH_CHANCE, LOW_CHANCE } from "@/model/surprise"

type Cuts = [low: number, high: number]

export function SignalLight({ chance, className = "", cuts = [LOW_CHANCE, HIGH_CHANCE] }: { chance: number; className?: string; cuts?: Cuts }) {
  const on = chance > cuts[1] ? "green" : chance < cuts[0] ? "red" : "amber"
  return (
    <div className={`signal ${className}`} aria-hidden>
      {(["red", "amber", "green"] as const).map((c) => <div key={c} className="lamp" data-on={on === c ? c : undefined} />)}
    </div>
  )
}

/**
 * A chance as a signal light + big number on a bar, with the low / high cutoffs marked.
 * Defaults are the winner model's; other predictions (e.g. "people like it") pass their own cuts and words.
 */
export function ChanceMeter({ chance, label = "Chance of being a winner", cuts = [LOW_CHANCE, HIGH_CHANCE], words = ["long shot", "toss-up", "likely winner"] }: {
  chance: number; label?: string; cuts?: Cuts; words?: [string, string, string]
}) {
  const tone = chance > cuts[1] ? "bg-[var(--signal-green)]" : chance < cuts[0] ? "bg-[var(--signal-red)]" : "bg-[var(--signal-amber)]"
  return (
    <div className="flex items-center gap-5">
      <SignalLight chance={chance} cuts={cuts} />
      <div className="flex-1">
        <div className="text-sm text-muted-foreground">{label}</div>
        <div className="font-heading text-6xl leading-none tabular-nums">{pct(chance)}</div>
        <div className="relative mt-3 h-2 rounded-full bg-muted" role="meter" aria-label={label} aria-valuenow={Math.round(chance * 100)} aria-valuemin={0} aria-valuemax={100}>
          <div className={`h-full rounded-full transition-all duration-300 ${tone}`} style={{ width: `${chance * 100}%` }} />
          {cuts.map((c) => (
            <div key={c} className="absolute top-[-3px] h-[14px] w-px bg-foreground/40" style={{ left: `${c * 100}%` }} />
          ))}
        </div>
        <div className="mt-1 flex justify-between text-[11px] text-muted-foreground">{words.map((w) => <span key={w}>{w}</span>)}</div>
      </div>
    </div>
  )
}
