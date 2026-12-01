import { times } from "@/lib/format"
import { BIG_WIN, WIN } from "@/model/surprise"

// Log scale from 0.1x to 20x, so a flop, the winner line and a breakout all fit on one bar.
const MIN = 0.1, MAX = 20
const pos = (m: number) => (Math.log(Math.min(Math.max(m, MIN), MAX) / MIN) / Math.log(MAX / MIN)) * 100

/** Actual US return (gross / budget) as a big number on a bar, with the winner and big-win lines marked. */
export function ReturnMeter({ mult }: { mult: number }) {
  const tone = mult >= WIN ? "var(--signal-green)" : "var(--signal-red)"
  const verdict = mult >= BIG_WIN ? "Big winner" : mult >= WIN ? "Winner" : "Not a winner"
  return (
    <div>
      <div className="text-sm text-muted-foreground">What it actually returned</div>
      <div className="flex items-baseline gap-3">
        <div className="font-heading text-6xl leading-none tabular-nums" style={{ color: tone }}>{times(mult)}</div>
        <div className="text-sm font-medium" style={{ color: tone }}>{verdict}</div>
      </div>
      <div className="relative mt-3 h-2 rounded-full bg-muted" role="meter" aria-label="US return" aria-valuenow={mult} aria-valuemin={0}>
        <div className="h-full rounded-full transition-all duration-300" style={{ width: `${pos(mult)}%`, background: tone }} />
        {[WIN, BIG_WIN].map((c) => <div key={c} className="absolute top-[-3px] h-[14px] w-px bg-foreground/50" style={{ left: `${pos(c)}%` }} />)}
      </div>
      <div className="relative mt-1 h-4 text-[11px] text-muted-foreground">
        <span className="absolute left-0">0.1×</span>
        <span className="absolute -translate-x-1/2" style={{ left: `${pos(WIN)}%` }}>{WIN}× winner</span>
        <span className="absolute -translate-x-1/2" style={{ left: `${pos(BIG_WIN)}%` }}>{BIG_WIN}×</span>
        <span className="absolute right-0">20×+</span>
      </div>
    </div>
  )
}
