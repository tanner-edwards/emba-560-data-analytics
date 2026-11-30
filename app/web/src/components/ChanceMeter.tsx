import { pct } from "@/lib/format"
import { HIGH_CHANCE, LOW_CHANCE } from "@/model/surprise"

export function SignalLight({ chance, className = "" }: { chance: number; className?: string }) {
  const on = chance > HIGH_CHANCE ? "green" : chance < LOW_CHANCE ? "red" : "amber"
  return (
    <div className={`signal ${className}`} aria-hidden>
      {(["red", "amber", "green"] as const).map((c) => <div key={c} className="lamp" data-on={on === c ? c : undefined} />)}
    </div>
  )
}

/** Winner chance as a signal light + big number on a bar, with the low / high cutoffs marked. */
export function ChanceMeter({ chance, label = "Chance of being a winner" }: { chance: number; label?: string }) {
  const tone = chance > HIGH_CHANCE ? "bg-[var(--signal-green)]" : chance < LOW_CHANCE ? "bg-[var(--signal-red)]" : "bg-[var(--signal-amber)]"
  return (
    <div className="flex items-center gap-5">
      <SignalLight chance={chance} />
      <div className="flex-1">
        <div className="text-sm text-muted-foreground">{label}</div>
        <div className="font-heading text-6xl leading-none tabular-nums">{pct(chance)}</div>
        <div className="relative mt-3 h-2 rounded-full bg-muted" role="meter" aria-label={label} aria-valuenow={Math.round(chance * 100)} aria-valuemin={0} aria-valuemax={100}>
          <div className={`h-full rounded-full transition-all duration-300 ${tone}`} style={{ width: `${chance * 100}%` }} />
          {[LOW_CHANCE, HIGH_CHANCE].map((c) => (
            <div key={c} className="absolute top-[-3px] h-[14px] w-px bg-foreground/40" style={{ left: `${c * 100}%` }} />
          ))}
        </div>
        <div className="mt-1 flex justify-between text-[11px] text-muted-foreground"><span>long shot</span><span>toss-up</span><span>likely winner</span></div>
      </div>
    </div>
  )
}
