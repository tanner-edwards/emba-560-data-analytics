import { Link } from "react-router-dom"
import { buttonVariants } from "@/components/ui/button"
import { Card, CardContent } from "@/components/ui/card"
import { img } from "@/lib/tmdb"
import { useData } from "@/lib/useData"
import { surprise } from "@/model/surprise"

// Placeholder until Matt's report lands here (spec: home = the report).
export function HomePage() {
  const { films, phrases } = useData()
  const surprises = films
    .filter((f) => f.inPop && f.mult != null && f.chanceSrc === "oof" && f.chance < 0.2 && f.mult >= 5 && f.poster && f.budget >= 10e6)
    .sort((a, b) => b.mult! - a.mult!).slice(0, 6)

  return (
    <div className="space-y-8">
      <section className="space-y-3 py-6">
        <h1 className="font-heading text-4xl font-bold sm:text-5xl">Which movies will be winners?</h1>
        <p className="max-w-2xl text-lg text-muted-foreground">
          We built a model that picks likely box-office winners (US gross of at least 1.25× budget) using only what a studio knows before release.
          Search any movie, or build your own.
        </p>
        <Link to="/build" className={buttonVariants({ size: "lg" })}>Build a movie</Link>
      </section>
      <section>
        <h2 className="mb-3 font-heading text-xl font-semibold">Movies that fooled the model</h2>
        <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-6">
          {surprises.map((f) => (
            <Link key={f.uid} to={`/movie/${f.id}`}>
              <Card className="h-full overflow-hidden pt-0 transition hover:ring-2 hover:ring-primary">
                <img src={img(f.poster, "w342")} alt={`${f.title} poster`} className="aspect-[2/3] w-full object-cover" />
                <CardContent className="space-y-1 text-sm">
                  <div className="font-medium">{f.title}</div>
                  <div className="text-xs text-muted-foreground">{surprise(phrases, f.chance, f.mult!, f.uid).phrase}</div>
                </CardContent>
              </Card>
            </Link>
          ))}
        </div>
      </section>
    </div>
  )
}
