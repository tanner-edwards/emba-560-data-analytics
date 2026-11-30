import { useEffect, useMemo, useState, type ReactNode } from "react"
import { useSearchParams } from "react-router-dom"
import { ChanceMeter } from "@/components/ChanceMeter"
import { Button } from "@/components/ui/button"
import { Card, CardContent } from "@/components/ui/card"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"
import { Slider } from "@/components/ui/slider"
import { Switch } from "@/components/ui/switch"
import { money, pct } from "@/lib/format"
import { hasTmdbKey, movieDetails } from "@/lib/tmdb"
import { useData } from "@/lib/useData"
import { canonicalCompanies, inputsFromTmdb, trackRecord } from "@/model/inputs"
import { contributions, score, type ModelInputs } from "@/model/score"

type Field = keyof ModelInputs

const BLANK: ModelInputs = {
  fin_budget: 30e6, log_budget: Math.log10(30e6), runtime_min: 105, sequel: 0, major_producer: 1,
  director_prior_films: 0, director_prior_hit_rate: null, company_prior_films: 0, company_prior_hit_rate: null,
  rating_overlap_competition: null, mpaa_rating: "PG-13", primary_genre: "Comedy", origin_group: "US only",
  distributor_group: "Major", release_weekday: "Friday",
}

const LABELS: Record<string, string> = {
  budget: "Budget", runtime_min: "Runtime", sequel: "Sequel", major_producer: "Major studio producing",
  director_prior_films: "Director experience", director_prior_hit_rate: "Director's hit rate", director_has_history: "Director has scored films",
  company_prior_films: "Studio experience", company_prior_hit_rate: "Studio's hit rate", company_has_history: "Studio has scored films",
  rating_overlap_competition: "Competition", mpaa_rating: "Rating", primary_genre: "Genre", origin_group: "Origin",
  distributor_group: "Distributor", release_weekday: "Opening day",
}

function Row({ label, note, children }: { label: string; note?: string; children: ReactNode }) {
  return (
    <div className="space-y-1.5">
      <Label className="flex items-baseline justify-between gap-2">
        <span>{label}</span>
        {note && <span className="text-[11px] font-normal text-amber-600 dark:text-amber-400">expected: {note}</span>}
      </Label>
      {children}
    </div>
  )
}

function Pick({ value, options, onChange }: { value: string; options: string[]; onChange: (v: string) => void }) {
  return (
    <Select value={value} onValueChange={(v) => v != null && onChange(v as string)}>
      <SelectTrigger className="w-full"><SelectValue /></SelectTrigger>
      <SelectContent>{options.map((o) => <SelectItem key={o} value={o}>{o}</SelectItem>)}</SelectContent>
    </Select>
  )
}

export function BuildPage() {
  const data = useData()
  const { model, filmsById, history, studios, upcoming, films } = data
  const [params] = useSearchParams()
  const from = Number(params.get("from")) || null
  const up = upcoming.find((u) => u.id === Number(params.get("upcoming")))

  const [start, setStart] = useState<{ x: ModelInputs; expected: Partial<Record<Field, string>>; title?: string }>({ x: BLANK, expected: {} })
  const [x, setX] = useState<ModelInputs>(BLANK)
  const [expected, setExpected] = useState<Partial<Record<Field, string>>>({})
  const [director, setDirector] = useState("")
  const [company, setCompany] = useState("")

  useEffect(() => {
    const apply = (s: typeof start) => { setStart(s); setX(s.x); setExpected(s.expected) }
    if (up) {
      const ex: Partial<Record<Field, string>> = {}
      for (const [k, v] of Object.entries(up.expected)) if (v) ex[k as Field] = "best guess"
      setDirector(up.director ?? ""); setCompany(up.companies ?? "")
      return apply({ x: up.x, expected: ex, title: up.title })
    }
    if (!from) return apply({ x: BLANK, expected: {} })
    const f = filmsById.get(from)
    if (f) return apply({ x: f.x, expected: {}, title: f.title })
    if (hasTmdbKey) {
      movieDetails(from).then((d) => inputsFromTmdb(data, d)).then((p) =>
        apply({ x: p.x, expected: p.expected as Partial<Record<Field, string>>, title: undefined }))
    }
  }, [from, up, filmsById, data])

  const set = (patch: ModelInputs) => {
    setX((cur) => ({ ...cur, ...patch }))
    setExpected((e) => { const n = { ...e }; for (const k of Object.keys(patch)) delete n[k as Field]; return n })
  }

  const directorNames = useMemo(() => Object.entries(history.director).filter(([, v]) => v.length >= 3).map(([k]) => k), [history])
  const companyNames = useMemo(() => Object.entries(history.company).filter(([, v]) => v.length >= 5).map(([k]) => k), [history])

  const chance = score(model, x)
  const { parts } = contributions(model, x)
  const startChance = score(model, start.x)
  const movers = Object.entries(parts)
    .map(([k, v]) => [k, v - (contributions(model, BLANK).parts[k] ?? 0)] as const)
    .filter(([, v]) => Math.abs(v) > 0.05).sort((a, b) => Math.abs(b[1]) - Math.abs(a[1])).slice(0, 5)

  const budget = x.fin_budget ?? 30e6
  const similar = films.filter((f) => f.inPop && f.genre === x.primary_genre && f.rating === x.mpaa_rating &&
    f.budget >= budget / 2 && f.budget <= budget * 2).length

  const genres = [...model.keep_genres, "Other"]
  const lb = Math.log10(budget)

  return (
    <div className="space-y-6">
      <div>
        <h1 className="font-heading text-5xl leading-none">Build a movie</h1>
        <p className="text-muted-foreground">{start.title ? <>Starting from <b>{start.title}</b>. Change anything and watch the chance move.</> : "Pick the ingredients and see your chance of a winner."}</p>
      </div>

      <div className="grid gap-6 lg:grid-cols-[1fr_360px]">
        <Card>
          <CardContent className="grid gap-5 sm:grid-cols-2">
            <Row label={`Budget: ${money(budget)}`} note={expected.fin_budget}>
              <Slider min={6} max={8.7} step={0.01} value={[lb]} onValueChange={(v) => {
                const b = Math.round(10 ** (Array.isArray(v) ? v[0] : v) / 1e5) * 1e5
                set({ fin_budget: b, log_budget: Math.log10(b) })
              }} />
            </Row>
            <Row label={`Runtime: ${x.runtime_min ?? "?"} min`} note={expected.runtime_min}>
              <Slider min={70} max={200} step={1} value={[x.runtime_min ?? 105]} onValueChange={(v) => set({ runtime_min: Array.isArray(v) ? v[0] : v })} />
            </Row>
            <Row label="Genre" note={expected.primary_genre}>
              <Pick value={x.primary_genre && genres.includes(x.primary_genre) ? x.primary_genre : "Other"} options={genres} onChange={(v) => set({ primary_genre: v })} />
            </Row>
            <Row label="Rating" note={expected.mpaa_rating}>
              <Pick value={x.mpaa_rating ?? "PG-13"} options={["G", "PG", "PG-13", "R", "NR"]} onChange={(v) => set({ mpaa_rating: v })} />
            </Row>
            <Row label="Distributor" note={expected.distributor_group}>
              <Pick value={x.distributor_group === "Blank" || !x.distributor_group ? "Other" : x.distributor_group} options={["Major", "Mini-major", "Specialty", "Other"]} onChange={(v) => set({ distributor_group: v })} />
            </Row>
            <Row label="Opening day" note={expected.release_weekday}>
              <Pick value={x.release_weekday ?? "Friday"} options={["Friday", "Wednesday", "Other day"]} onChange={(v) => set({ release_weekday: v })} />
            </Row>
            <Row label="Origin" note={expected.origin_group}>
              <Pick value={x.origin_group ?? "US only"} options={["US only", "US co-production", "non-US"]} onChange={(v) => set({ origin_group: v })} />
            </Row>
            <div className="flex items-end gap-6">
              <label className="flex items-center gap-2 text-sm"><Switch checked={!!x.sequel} onCheckedChange={(c) => set({ sequel: c ? 1 : 0 })} /> Sequel</label>
              <label className="flex items-center gap-2 text-sm"><Switch checked={!!x.major_producer} onCheckedChange={(c) => set({ major_producer: c ? 1 : 0 })} /> Major studio producing</label>
            </div>
            <Row label={`Director: ${x.director_prior_films ?? 0} earlier films${x.director_prior_hit_rate != null ? `, ${pct(x.director_prior_hit_rate)} winners` : ""}`} note={expected.director_prior_hit_rate}>
              <Input list="directors" placeholder="Type a director…" value={director} onChange={(e) => {
                setDirector(e.target.value)
                const r = trackRecord(history.director, [e.target.value], undefined)
                if (r.films || !e.target.value) set({ director_prior_films: r.films, director_prior_hit_rate: r.hitRate })
              }} />
              <datalist id="directors">{director.length >= 2 && directorNames.filter((n) => n.includes(director.toLowerCase())).slice(0, 20).map((n) => <option key={n} value={n} />)}</datalist>
            </Row>
            <Row label={`Studio: ${x.company_prior_films ?? 0} earlier films${x.company_prior_hit_rate != null ? `, ${pct(x.company_prior_hit_rate)} winners` : ""}`} note={expected.company_prior_hit_rate}>
              <Input list="companies" placeholder="Type a production company…" value={company} onChange={(e) => {
                setCompany(e.target.value)
                const r = trackRecord(history.company, canonicalCompanies(studios, [e.target.value]), undefined)
                if (r.films || !e.target.value) set({ company_prior_films: r.films, company_prior_hit_rate: r.hitRate })
              }} />
              <datalist id="companies">{company.length >= 2 && companyNames.filter((n) => n.includes(company.toLowerCase())).slice(0, 20).map((n) => <option key={n} value={n} />)}</datalist>
            </Row>
          </CardContent>
        </Card>

        <div className="space-y-4 lg:sticky lg:top-20 lg:self-start">
          <Card>
            <CardContent className="space-y-4">
              <ChanceMeter chance={chance} />
              {start.title && Math.abs(chance - startChance) > 0.005 && (
                <p className="text-sm">{chance > startChance ? "▲" : "▼"} {pct(Math.abs(chance - startChance))} vs. the real {start.title} ({pct(startChance)})</p>
              )}
              <p className="text-xs text-muted-foreground">
                {similar >= 10 ? `${similar} real films look like this (same genre and rating, budget within 2×).`
                  : similar > 0 ? `Only ${similar} real films look like this. Treat it as a rough guess.`
                  : "No real films look like this. The model is guessing."}
              </p>
              <Button variant="outline" className="w-full" onClick={() => { setX(start.x); setExpected(start.expected); setDirector(""); setCompany("") }}>Reset</Button>
            </CardContent>
          </Card>
          {movers.length > 0 && (
            <Card>
              <CardContent>
                <div className="mb-2 text-sm font-medium">Biggest pushes vs. a plain $30M PG-13 comedy</div>
                <ul className="space-y-1 text-sm">
                  {movers.map(([k, v]) => (
                    <li key={k} className="flex justify-between"><span>{LABELS[k] ?? k}</span><span className={v > 0 ? "text-emerald-600" : "text-rose-600"}>{v > 0 ? "▲ helps" : "▼ hurts"}</span></li>
                  ))}
                </ul>
              </CardContent>
            </Card>
          )}
        </div>
      </div>
    </div>
  )
}
