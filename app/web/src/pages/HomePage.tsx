import { lazy, Suspense, type ReactNode } from "react"
import { Link } from "react-router-dom"
import { ArrowLeftRight, CalendarClock, ChartScatter, Clapperboard, Search } from "lucide-react"
import { buttonVariants } from "@/components/ui/button"
import { Card, CardContent } from "@/components/ui/card"
import { times } from "@/lib/format"
import { img } from "@/lib/tmdb"
import { useData } from "@/lib/useData"
import { DropChart, OddsChart, YearsChart } from "@/components/ModelCharts"

// Recharts is heavy; load the histogram only when the homepage renders it.
const ReturnHistogram = lazy(() => import("@/components/ReturnHistogram").then((m) => ({ default: m.ReturnHistogram })))

// Home = how the model works and where it falls short, from the A10 briefing decks (v7, and v8: deck/A10_Briefing_v8.pptx),
// told for classmates: no business framing. Results are the sealed 2016-19 test unless noted.

/** Ask the layout to open the nav search (Layout listens for this event). */
const openSearch = () => window.dispatchEvent(new Event("greenlight:search"))

function Section({ kicker, title, children }: { kicker: string; title: string; children: ReactNode }) {
  return (
    <section className="space-y-4">
      <div>
        <div className="text-xs uppercase tracking-widest text-primary">{kicker}</div>
        <h2 className="font-heading text-4xl leading-none sm:text-5xl">{title}</h2>
      </div>
      {children}
    </section>
  )
}

function Big({ value, label, note }: { value: string; label: string; note?: string }) {
  return (
    <Card>
      <CardContent className="space-y-1">
        <div className="font-heading text-6xl leading-none tabular-nums text-primary">{value}</div>
        <div className="text-sm">{label}</div>
        {note && <div className="text-xs text-muted-foreground">{note}</div>}
      </CardContent>
    </Card>
  )
}

const INPUTS: [string, string[]][] = [
  ["The money", ["Production budget"]],
  ["The movie", ["Genre", "MPA rating", "Runtime", "Sequel or not"]],
  ["Who's behind it", ["Distributor type", "A major studio producing", "The studio's track record", "The director's track record"]],
  ["When and where", ["Opening day of the week", "Same-rating competition that month", "US, co-production or foreign"]],
]

const BLIND: { title: string; body: string; films: [string, number][] }[] = [
  { title: "Expensive late sequels", body: "It leans on \"big budget + sequel + major studio.\" In 2023 that stopped working: it liked these, and they lost money in US theaters. Some earn it back abroad, which a US-only winner line can't see.",
    films: [["Cars 3", 2017], ["The Marvels", 2023], ["Fast X", 2023], ["Indiana Jones and the Dial of Destiny", 2023]] },
  { title: "Cheap breakouts", body: "Small originals from small distributors look like long shots on paper. A few become huge hits.",
    films: [["Sound of Freedom", 2023], ["Talk to Me", 2023], ["Pearl", 2022]] },
  { title: "Indie and foreign films", body: "It found 2 of 39 winners from specialty labels and 0 of 7 from foreign films. Treat its picks there with care.", films: [] },
  { title: "Big-studio films alone", body: "Among only major and mini-major releases, it barely beats a simple genre-and-budget rule (+1.4 points).", films: [] },
]

const PLAY = [
  { icon: Search, title: "Find a movie", body: "Any film, any year. See its chance, what it actually made, and whether the model saw it coming.", action: openSearch },
  { icon: CalendarClock, title: "Coming soon", body: "20 films that haven't opened yet. Will they make money? Will people like them?", to: "/coming-soon" },
  { icon: ChartScatter, title: "Explore the data", body: "Budget vs. return for 4,941 films, winner rates by genre and studio, and the biggest hits and flops.", to: "/explore" },
  { icon: ArrowLeftRight, title: "Worth it?", body: "Slide from \"critics love it\" to \"makes money\" and see what kind of movie lands where.", to: "/worth-or-money" },
  { icon: Clapperboard, title: "Build a movie", body: "Pick a budget, genre, rating and team, and watch the chance move.", to: "/build" },
]

export function HomePage() {
  const { films } = useData()
  const find = (t: string, y: number) => films.find((f) => f.title === t && f.year === y)
  const mults = films.filter((f) => f.inPop && f.mult != null).map((f) => f.mult!)
  const endgame = find("Avengers: Endgame", 2019)
  const getOut = find("Get Out", 2017)

  return (
    <div className="space-y-16 pb-8">
      <section className="space-y-4 py-6">
        <h1 className="font-heading text-6xl leading-[0.9] sm:text-8xl">Can you spot a hit<br />before it opens?</h1>
        <p className="max-w-2xl text-lg text-muted-foreground">
          Greenlight is a model that ranks movies by their chance of being a box-office winner, using only what's known before release.
          We trained it on 4,941 US theatrical films from 2000–2023, then tested it on years it had never seen.
        </p>
        <div className="flex flex-wrap gap-3">
          <button onClick={openSearch} className={buttonVariants({ size: "lg" })}>Find a movie</button>
          <Link to="/coming-soon" className={buttonVariants({ size: "lg", variant: "outline" })}>See what's coming</Link>
        </div>
      </section>

      <Section kicker="What it predicts" title="A winner makes back 1.25× its budget">
        <p className="max-w-3xl text-muted-foreground">
          A film is a <b className="text-foreground">winner</b> when its US box office reaches at least 1.25 times its production budget, roughly the industry's
          rule of thumb for breaking even once worldwide sales are counted. About 1 in 3 films qualify. The model gives every film a chance of clearing that bar.
        </p>
        <Suspense fallback={<div className="h-72 rounded-xl bg-muted/30" />}>
          <ReturnHistogram mults={mults} title={`How ${mults.length.toLocaleString()} films actually did`} />
        </Suspense>
        <p className="max-w-3xl text-sm text-muted-foreground">
          Most films don't earn their budget back in US theaters: the typical one returns about 0.7×. And the most dollars isn't the best return.
          {endgame && <> <Link to={`/movie/${endgame.id}`} className="text-foreground underline-offset-4 hover:underline">Avengers: Endgame</Link> took in $858M in the US, but on a $356M budget that's {times(endgame.mult)}.</>}
        </p>
      </Section>

      <Section kicker="What it looks at" title="Twelve things a studio knows before opening day">
        <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
          {INPUTS.map(([group, items]) => (
            <Card key={group}>
              <CardContent className="space-y-2">
                <div className="font-heading text-2xl leading-none">{group}</div>
                <ul className="space-y-1 text-sm text-muted-foreground">{items.map((i) => <li key={i}>{i}</li>)}</ul>
              </CardContent>
            </Card>
          ))}
        </div>
        <p className="max-w-3xl text-sm text-muted-foreground">
          What it <i>can't</i> see: cast, script, trailers, marketing spend and reviews. Those only exist (or only leak out) after a studio commits.
        </p>
        <div className="grid gap-3 lg:grid-cols-2">
          <Card><CardContent className="space-y-3">
            <div className="font-heading text-2xl leading-none">What moves the odds</div>
            <OddsChart />
          </CardContent></Card>
          <Card><CardContent className="space-y-3">
            <div className="font-heading text-2xl leading-none">What carries the model</div>
            <DropChart />
            <p className="text-sm text-muted-foreground">
              One surprise: the director's track record barely registers. Once the studio's record, budget and rating are known, the model picked
              slightly better without it.
            </p>
          </CardContent></Card>
        </div>
      </Section>

      <Section kicker="How well it does" title="On films it never saw, it catches more winners">
        <div className="grid gap-3 sm:grid-cols-3">
          <Big value="44%" label="of all winners were in its top 20% of picks" note="A simple genre-and-budget rule caught 32%." />
          <Big value="80%" label="of its top picks turned out to be winners" note="Picking at random: 36%." />
          <Big value="+17" label="points ahead of the simple rule through 2020–23" note="It kept its edge through COVID and the recovery." />
        </div>
        <p className="max-w-3xl text-sm text-muted-foreground">
          In real terms: across the four test years its 171 top picks held 136 winners, against 98 for the simple rule. That's about 10 more winners a year,
          {getOut && <> and it even picked <Link to={`/movie/${getOut.id}`} className="text-foreground underline-offset-4 hover:underline">Get Out</Link> ({times(getOut.mult)}), Jordan Peele's first film</>}.
        </p>
        <Card><CardContent className="space-y-3">
          <div className="font-heading text-2xl leading-none">It beat the rule every single year</div>
          <YearsChart />
        </CardContent></Card>
        <p className="text-xs text-muted-foreground">Trained on 2000–2015, tested once on 856 films from 2016–2019. Its top 20% are the films it ranked highest each year.</p>
      </Section>

      <Section kicker="A word of caution" title="Trust the ranking, not the percentages">
        <div className="grid gap-3 sm:grid-cols-2">
          <Card><CardContent className="space-y-1">
            <div className="font-heading text-2xl leading-none">Before COVID: honest</div>
            <p className="text-sm text-muted-foreground">On the test years it predicted 35% winners, and 36% actually won.</p>
          </CardContent></Card>
          <Card><CardContent className="space-y-1">
            <div className="font-heading text-2xl leading-none">After COVID: too hopeful</div>
            <p className="text-sm text-muted-foreground">In 2020–23 it predicted 43% winners and only 26% won. The whole market shrank, but its order still held up.</p>
          </CardContent></Card>
        </div>
        <p className="max-w-3xl text-sm text-muted-foreground">So a 60% doesn't mean "6 in 10." It means "more likely than most films." Use the chances to compare movies, not as odds.</p>
      </Section>

      <Section kicker="Where it's blind" title="What the model misses">
        <div className="grid gap-3 lg:grid-cols-2">
          {BLIND.map((b) => (
            <Card key={b.title}>
              <CardContent className="space-y-3">
                <div className="font-heading text-2xl leading-none">{b.title}</div>
                <p className="text-sm text-muted-foreground">{b.body}</p>
                {b.films.length > 0 && (
                  <div className="flex gap-3">
                    {b.films.map(([t, y]) => {
                      const f = find(t, y)
                      if (!f?.id) return null
                      return (
                        <Link key={t} to={`/movie/${f.id}`} className="w-20 text-xs hover:opacity-80">
                          {f.poster ? <img src={img(f.poster, "w185")} alt={`${t} poster`} className="mb-1 aspect-[2/3] w-full rounded-md object-cover" /> : <div className="mb-1 aspect-[2/3] rounded-md bg-muted" />}
                          <div className="leading-tight">{t}</div>
                          <div className="text-muted-foreground">{times(f.mult)} return</div>
                        </Link>
                      )
                    })}
                  </div>
                )}
              </CardContent>
            </Card>
          ))}
        </div>
      </Section>

      <Section kicker="Now you try" title="Play with it">
        <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-5">
          {PLAY.map((p) => {
            const body = (
              <Card className="h-full transition hover:ring-2 hover:ring-primary">
                <CardContent className="space-y-2">
                  <p.icon className="size-6 text-primary" aria-hidden />
                  <div className="font-heading text-2xl leading-none">{p.title}</div>
                  <p className="text-sm text-muted-foreground">{p.body}</p>
                </CardContent>
              </Card>
            )
            return p.to
              ? <Link key={p.title} to={p.to}>{body}</Link>
              : <button key={p.title} onClick={p.action} className="text-left">{body}</button>
          })}
        </div>
      </Section>
    </div>
  )
}
