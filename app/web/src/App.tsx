import { lazy, Suspense } from "react"
import { BrowserRouter, Route, Routes } from "react-router-dom"
import { Layout } from "@/components/Layout"
import { ScrollToTop } from "@/components/ScrollToTop"
import { DataProvider } from "@/lib/useData"
import { CollectionsPage } from "@/pages/CollectionsPage"
import { ComingSoonPage } from "@/pages/ComingSoonPage"
import { UpcomingPage } from "@/pages/UpcomingPage"
import { BuildPage } from "@/pages/BuildPage"
import { HomePage } from "@/pages/HomePage"
import { MoviePage } from "@/pages/MoviePage"

const SliderPage = lazy(() => import("@/pages/SliderPage").then((m) => ({ default: m.SliderPage })))
const CollectionPage = lazy(() => import("@/pages/CollectionPage").then((m) => ({ default: m.CollectionPage })))
const ExplorePage = lazy(() => import("@/pages/ExplorePage").then((m) => ({ default: m.ExplorePage })))

export default function App() {
  return (
    <DataProvider>
      <BrowserRouter>
        <ScrollToTop />
        <Routes>
          <Route element={<Layout />}>
            <Route index element={<HomePage />} />
            <Route path="movie/:id" element={<MoviePage />} />
            <Route path="build" element={<BuildPage />} />
            <Route path="explore" element={<Suspense fallback={<p className="text-muted-foreground">Loading charts…</p>}><ExplorePage /></Suspense>} />
            <Route path="explore/collections" element={<CollectionsPage />} />
            <Route path="worth-or-money" element={<Suspense fallback={<p className="text-muted-foreground">Loading…</p>}><SliderPage /></Suspense>} />
            <Route path="coming-soon" element={<ComingSoonPage />} />
            <Route path="coming-soon/:id" element={<UpcomingPage />} />
            <Route path="collection/:slug" element={<Suspense fallback={<p className="text-muted-foreground">Loading…</p>}><CollectionPage /></Suspense>} />
            <Route path="*" element={<p>Nothing showing on this screen. Try the search.</p>} />
          </Route>
        </Routes>
      </BrowserRouter>
    </DataProvider>
  )
}
