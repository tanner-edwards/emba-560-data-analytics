import { BrowserRouter, Route, Routes } from "react-router-dom"
import { Layout } from "@/components/Layout"
import { DataProvider } from "@/lib/useData"
import { ComingSoonPage } from "@/pages/ComingSoonPage"
import { BuildPage } from "@/pages/BuildPage"
import { HomePage } from "@/pages/HomePage"
import { MoviePage } from "@/pages/MoviePage"

export default function App() {
  return (
    <DataProvider>
      <BrowserRouter>
        <Routes>
          <Route element={<Layout />}>
            <Route index element={<HomePage />} />
            <Route path="movie/:id" element={<MoviePage />} />
            <Route path="build" element={<BuildPage />} />
            <Route path="coming-soon" element={<ComingSoonPage />} />
            <Route path="*" element={<p>Nothing showing on this screen. Try the search.</p>} />
          </Route>
        </Routes>
      </BrowserRouter>
    </DataProvider>
  )
}
