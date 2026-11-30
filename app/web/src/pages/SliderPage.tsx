import { useEffect, useMemo, useState, type ReactNode } from "react"
import { Link } from "react-router-dom"
import { Card, CardContent } from "@/components/ui/card"
import { Label } from "@/components/ui/label"
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"
import { Slider } from "@/components/ui/slider"
import { Switch } from "@/components/ui/switch"
import { money, pct } from "@/lib/format"
import { backing, lean, loadSlider, mixOf, pickRecipe, sameMix, scoreMix, type Mix, type Recipe, type SliderData } from "@/lib/slider"
import { img } from "@/lib/tmdb"
import { useData } from "@/lib/useData"

const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
const DIRECTORS: Record<string, string> = { "first-timer": "First-timer", typical: "Typical", "proven with critics": "Proven with critics" }
const LO = -0.7, HI = 0.9 // recipe leans run about -0.5 to 0.75; room for custom mixes past the ends

function Field({ label, children }: { label: string; children: ReactNode }) {
  return <div className="space-y-1.5"><Label>{label}</Label>{children}</div>
}

function Pick({ value, options, onChange, show = (o: string) => o }: { value: string; options: string[]; onChange: (v: string) => void; show?: (o: string) => string }) {
  return (
    <Select value={value} onValueChange={(v) => v != null && onChange(v as string)}>
      <SelectTrigger className="w-full"><SelectValue>{show(value)}</SelectValue></SelectTrigger>
      <SelectContent>{options.map((o) => <SelectItem key={o} value={o}>{show(o)}</SelectItem>)}</SelectContent>
    </Select>
  )
}

function Big({ label, value, range, hint }: { label: string; value: number; range?: [number, number]; hint: string }) {
  return (
    <div>
      <div className="text-sm text-muted-foreground">{label}</div>
      <div className="font-heading text-6xl leading-none tabular-nums">{pct(value)}</div>
      <div className="text-xs text-muted-foreground">{range ? `90% range ${pct(range[0])}–${pct(range[1])}` : hint}</div>
    </div>
  )
}

export function SliderPage() {
  const [d, setD] = useState<SliderData | null>(null)
  const [err, setErr] = useState<string | null>(null)
  useEffect(() => { loadSlider().then(setD, (e: Error) => setErr(e.message)) }, [])
  if (err) return <p className="text-destructive">{err}</p>
  if (!d) return <p className="text-muted-foreground">Loading…</p>
  return <SliderBody d={d} />
}

function SliderBody({ d }: { d: SliderData }) {
  const { filmsById } = useData()
  const [director, setDirector] = useState("typical")
  const [mix, setMix] = useState<Mix>(() => mixOf(pickRecipe(d, 0, "typical")))
  const [drag, setDrag] = useState<number | null>(null) // thumb position while dragging; snaps to the recipe's lean on release

  const s = scoreMix(d, mix, director)
  const l = lean(s)
  const recipe: Recipe | undefined = useMemo(() => d.recipes.find((r) => sameMix(mixOf(r), mix)), [d, mix])
  const n = recipe ? recipe.films : backing(d, mix)
  const sc = recipe?.scores[director]
  const set = (patch: Partial<Mix>) => setMix((m) => ({ ...m, ...patch }))

  const support = n >= 5 ? { text: `Solid: ${n} real wide releases share this genre, rating, budget size, runtime and month.`, tone: "text-[var(--signal-green)]" }
    : n > 0 ? { text: `Thin: only ${n} real film${n > 1 ? "s" : ""} match. Treat it as a rough guess.`, tone: "text-[var(--signal-amber)]" }
    : { text: "Guess: no real film matches this mix, so the model is extrapolating.", tone: "text-[var(--signal-red)]" }

  const pos = drag ?? Math.min(Math.max(l, LO), HI)
  const where = l < -0.15 ? "Leans worth seeing" : l > 0.15 ? "Leans makes money" : "Balanced"

  return (
    <div className="space-y-6">
      <div>
        <h1 className="font-heading text-5xl leading-none">Worth seeing or makes money?</h1>
        <p className="max-w-2xl text-muted-foreground">
          Slide between a movie critics and audiences love and one that makes its money back. The slider picks a real recipe; change any part below and the slider follows.
        </p>
      </div>

      <Card>
        <CardContent className="space-y-6">
          <div className="space-y-2">
            <div className="flex justify-between font-heading text-2xl leading-none">
              <span>Worth seeing</span>
              <span className="text-base text-muted-foreground">{where}</span>
              <span>Makes money</span>
            </div>
            <div className="relative">
              <Slider min={LO} max={HI} step={0.01} value={[pos]} aria-label="Worth seeing to makes money"
                className="py-3 [&_[data-slot=slider-range]]:bg-transparent [&_[data-slot=slider-track]]:h-2 [&_[data-slot=slider-track]]:bg-gradient-to-r [&_[data-slot=slider-track]]:from-[var(--signal-amber)] [&_[data-slot=slider-track]]:to-[var(--signal-green)]"
                onValueChange={(v) => {
                  const t = Array.isArray(v) ? v[0] : v
                  setDrag(t)
                  setMix(mixOf(pickRecipe(d, t, director)))
                }}
                onValueCommitted={() => setDrag(null)} />
              <div className="pointer-events-none absolute top-0 h-full w-px bg-foreground/40" style={{ left: `${((0 - LO) / (HI - LO)) * 100}%` }} />
            </div>
          </div>

          <div className="grid grid-cols-2 gap-6">
            <Big label="Worth seeing" value={s.worth} range={sc && [sc.worth_lo, sc.worth_hi]} hint="critics and audiences both 60%+" />
            <Big label="Makes money" value={s.money} range={sc && [sc.money_lo, sc.money_hi]} hint="US box office ≥ 1.25× budget" />
          </div>

          <p className={`text-sm ${support.tone}`}>{support.text}</p>

          {recipe && recipe.examples.length > 0 && (
            <div>
              <div className="mb-2 text-sm text-muted-foreground">Real films with this recipe</div>
              <div className="flex gap-3 overflow-x-auto pb-1">
                {recipe.examples.map((e) => {
                  const f = e.id ? filmsById.get(e.id) : undefined
                  const body = (
                    <div className="w-24 shrink-0 text-xs">
                      {f?.poster ? <img src={img(f.poster, "w185")} alt="" className="mb-1 aspect-[2/3] w-full rounded-md object-cover" /> : <div className="mb-1 aspect-[2/3] rounded-md bg-muted" />}
                      <div className="font-medium leading-tight">{e.title}</div>
                      <div className="text-muted-foreground">{e.year}</div>
                    </div>
                  )
                  return e.id ? <Link key={e.title} to={`/movie/${e.id}`} className="hover:opacity-80">{body}</Link> : <div key={e.title}>{body}</div>
                })}
              </div>
            </div>
          )}
        </CardContent>
      </Card>

      <Card>
        <CardContent className="grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
          <Field label="Director">
            <div className="grid grid-cols-3 overflow-hidden rounded-md border text-xs">
              {Object.entries(DIRECTORS).map(([k, v]) => (
                <button key={k} onClick={() => setDirector(k)} className={`px-2 py-2 ${director === k ? "bg-primary text-primary-foreground" : "text-muted-foreground hover:text-foreground"}`}>{v}</button>
              ))}
            </div>
          </Field>
          <Field label="Genre"><Pick value={mix.primary_genre} options={d.options.primary_genre} onChange={(v) => set({ primary_genre: v })} /></Field>
          <Field label="Rating"><Pick value={mix.mpaa_rating} options={d.options.mpaa_rating} onChange={(v) => set({ mpaa_rating: v })} /></Field>
          <Field label="Kind of story"><Pick value={mix.creative_type} options={d.options.creative_type} onChange={(v) => set({ creative_type: v })} /></Field>
          <Field label="Source"><Pick value={mix.source_group} options={d.options.source_group} onChange={(v) => set({ source_group: v })} /></Field>
          <Field label="Distributor"><Pick value={mix.distributor_group} options={d.options.distributor_group} onChange={(v) => set({ distributor_group: v })} /></Field>
          <Field label="Release month">
            <Pick value={String(mix.release_month)} options={MONTHS.map((_, i) => String(i + 1))} show={(o) => MONTHS[Number(o) - 1]} onChange={(v) => set({ release_month: Number(v) })} />
          </Field>
          <Field label={`Budget: ${money(mix.fin_budget)}`}>
            <Slider min={6} max={8.6} step={0.01} value={[Math.log10(mix.fin_budget)]}
              onValueChange={(v) => set({ fin_budget: Math.round(10 ** (Array.isArray(v) ? v[0] : v) / 1e5) * 1e5 })} />
          </Field>
          <Field label={`Runtime: ${Math.round(mix.runtime_min)} min`}>
            <Slider min={75} max={180} step={1} value={[mix.runtime_min]} onValueChange={(v) => set({ runtime_min: Array.isArray(v) ? v[0] : v })} />
          </Field>
          <label className="flex items-center gap-2 text-sm"><Switch checked={!!mix.sequel} onCheckedChange={(c) => set({ sequel: c ? 1 : 0 })} /> Sequel</label>
        </CardContent>
      </Card>

      <p className="text-xs text-muted-foreground">
        From our side study, not the main model: two models trained on 2,948 wide US releases from 2000–2019. "Worth seeing" means critics and audiences both scored it 60%+ on Rotten Tomatoes.
        These are patterns, not causes. A proven director goes with better reviews partly because those directors pick better projects.
      </p>
    </div>
  )
}
