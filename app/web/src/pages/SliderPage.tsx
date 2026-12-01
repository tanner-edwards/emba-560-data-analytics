import { useEffect, useMemo, useState, type ReactNode } from "react"
import { Link } from "react-router-dom"
import { Card, CardContent } from "@/components/ui/card"
import { Label } from "@/components/ui/label"
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"
import { Slider } from "@/components/ui/slider"
import { Switch } from "@/components/ui/switch"
import { money, pct, times } from "@/lib/format"
import { backing, closest, lean, loadSlider, mixOf, pickRecipe, sameMix, scoreMix, type Mix, type Recipe, type SliderData } from "@/lib/slider"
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
  const n = useMemo(() => backing(d, mix), [d, mix])
  const real = useMemo(() => closest(d, mix, director).slice(0, 40), [d, mix, director])
  const [showAll, setShowAll] = useState(false)
  const sc = recipe?.scores[director]
  const set = (patch: Partial<Mix>) => setMix((m) => ({ ...m, ...patch }))

  const support = n >= 5 ? { text: `Solid: ${n} real wide releases share this genre, rating, budget size, runtime and month.`, tone: "text-[var(--signal-green)]" }
    : n > 0 ? { text: `Thin: only ${n} real film${n > 1 ? "s" : ""} match. Treat it as a rough guess.`, tone: "text-[var(--signal-amber)]" }
    : { text: "Guess: no real film matches this mix, so the model is extrapolating.", tone: "text-[var(--signal-red)]" }

  const pos = drag ?? Math.min(Math.max(l, LO), HI)
  const frac = (pos - LO) / (HI - LO)
  const where = l < -0.15 ? "Leans worth seeing" : l > 0.15 ? "Leans makes money" : "Balanced"

  return (
    <div className="space-y-6">
      <div>
        <h1 className="font-heading text-5xl leading-none">Worth seeing or makes money?</h1>
        <p className="max-w-2xl text-sm text-muted-foreground">
          Slide between a movie critics and audiences love and one that makes its money back. Drag the dot to get the formula for that kind of movie, or change the movie and see where the dot lands.
        </p>
      </div>

      <Card>
        <CardContent className="space-y-3 pt-2">
          <div className="flex justify-between font-heading text-2xl leading-none sm:text-3xl">
            <span>Worth seeing</span>
            <span>Makes money</span>
          </div>
          <div className="relative pb-16">
            <Slider min={LO} max={HI} step={0.01} value={[pos]} aria-label="Worth seeing to makes money" className="answer-slider py-4"
              onValueChange={(v) => {
                const t = Array.isArray(v) ? v[0] : v
                setDrag(t)
                setMix(mixOf(pickRecipe(d, t, director)))
              }}
              onValueCommitted={() => setDrag(null)} />
            <div className="pointer-events-none absolute top-4 h-[34px] w-px bg-foreground/30" style={{ left: `${((0 - LO) / (HI - LO)) * 100}%` }} />
            <div className="answer-readout absolute top-[68px] whitespace-nowrap text-center" style={{ left: `${frac * 100}%`, transform: `translateX(-${frac * 100}%)` }}>
              <div className="font-heading text-2xl leading-none text-primary">{where}</div>
              <div className="text-xs text-muted-foreground tabular-nums">
                Worth seeing {pct(s.worth)} · Makes money {pct(s.money)}
              </div>
            </div>
          </div>
        </CardContent>
      </Card>

      <Card>
        <CardContent className="space-y-4">
          <div>
            <h2 className="font-heading text-3xl leading-none">The movie</h2>
            <p className="text-xs text-muted-foreground">Change anything and watch where the dot lands.</p>
          </div>
          <div className="grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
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
          </div>
        </CardContent>
      </Card>

      <Card>
        <CardContent className="space-y-3">
          <p className="text-xs text-muted-foreground">
            <span className={support.tone}>{support.text}</span>
            {sc && <> 90% ranges: worth seeing {pct(sc.worth_lo)}–{pct(sc.worth_hi)}, makes money {pct(sc.money_lo)}–{pct(sc.money_hi)}.</>}
          </p>
          {real.length > 0 && (
            <div>
              <div className="mb-2 text-sm text-muted-foreground">Closest real films, by how many of the 10 factors above they share</div>
              <div className="flex gap-3 overflow-x-auto pb-1">
                {real.slice(0, 8).map((e) => {
                  const f = e.id ? filmsById.get(e.id) : undefined
                  const body = (
                    <div className="w-24 shrink-0 text-xs">
                      {f?.poster ? <img src={img(f.poster, "w185")} alt="" className="mb-1 aspect-[2/3] w-full rounded-md object-cover" /> : <div className="mb-1 aspect-[2/3] rounded-md bg-muted" />}
                      <div className="font-medium leading-tight">{e.title}</div>
                      <div className="text-muted-foreground">{e.year} · <span className={e.match >= 0.8 ? "text-primary" : ""}>{pct(e.match)} match</span></div>
                    </div>
                  )
                  return e.id ? <Link key={`${e.title}-${e.year}`} to={`/movie/${e.id}`} className="hover:opacity-80">{body}</Link> : <div key={`${e.title}-${e.year}`}>{body}</div>
                })}
              </div>
              {real.length > 8 && (
                <button onClick={() => setShowAll((v) => !v)} className="mt-2 text-sm text-primary hover:underline">
                  {showAll ? "Show fewer" : `See the ${real.length} closest`}
                </button>
              )}
              {showAll && real.length > 8 && (
                <ul className="mt-2 grid gap-x-6 gap-y-1 text-sm sm:grid-cols-2">
                  {real.map((e) => (
                    <li key={`${e.title}-${e.year}`} className="flex justify-between gap-3 border-b border-border/50 py-1">
                      {e.id ? <Link to={`/movie/${e.id}`} className="truncate hover:text-primary">{e.title} <span className="text-muted-foreground">({e.year})</span></Link>
                        : <span className="truncate">{e.title} <span className="text-muted-foreground">({e.year})</span></span>}
                      <span className="shrink-0 tabular-nums text-muted-foreground">{pct(e.match)} match · {times(e.mult)}</span>
                    </li>
                  ))}
                </ul>
              )}
            </div>
          )}
        </CardContent>
      </Card>

      <p className="text-xs text-muted-foreground">
        From our side study, not the main model: two models trained on 2,948 wide US releases from 2000–2019. "Worth seeing" means critics and audiences both scored it 60%+ on Rotten Tomatoes.
        These are patterns, not causes. A proven director goes with better reviews partly because those directors pick better projects.
      </p>
    </div>
  )
}
