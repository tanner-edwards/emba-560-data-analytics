import { ArrowLeftRight, CalendarClock, ChartScatter, Clapperboard, Search } from "lucide-react"
import { useEffect, useRef, useState } from "react"
import { Link, NavLink, Outlet } from "react-router-dom"
import { SearchBox } from "./SearchBox"

// Nav order (Tanner): Explore, Find a movie, Coming soon, Worth it?, Build. Short labels; page titles keep long names.
type Item = { label: string; icon: typeof Search; to?: string }
const ITEMS: Item[] = [
  { to: "/explore", label: "Explore", icon: ChartScatter },
  { label: "Find a movie", icon: Search },
  { to: "/coming-soon", label: "Coming soon", icon: CalendarClock },
  { to: "/worth-or-money", label: "Worth it?", icon: ArrowLeftRight },
  { to: "/build", label: "Build", icon: Clapperboard },
]

const topCls = (active: boolean) =>
  `relative flex items-center py-1 transition-colors after:absolute after:inset-x-0 after:-bottom-[13px] after:h-0.5 after:rounded-full ${
    active ? "text-foreground after:bg-primary" : "text-muted-foreground hover:text-foreground after:bg-transparent"}`
const tabCls = (active: boolean) =>
  `flex flex-1 flex-col items-center gap-1 py-2 text-[11px] transition-colors ${active ? "text-primary" : "text-muted-foreground"}`

function useDesktop() {
  const q = "(min-width: 768px)"
  const [d, setD] = useState(() => window.matchMedia(q).matches)
  useEffect(() => {
    const m = window.matchMedia(q)
    const on = () => setD(m.matches)
    m.addEventListener("change", on)
    return () => m.removeEventListener("change", on)
  }, [])
  return d
}

export function Layout() {
  const [searching, setSearching] = useState(false)
  const desktop = useDesktop()
  const topNav = useRef<HTMLElement>(null)
  const bottom = useRef<HTMLDivElement>(null)

  // Close on Esc or a tap outside the nav; "/" opens it (unless you're typing somewhere).
  useEffect(() => {
    const key = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement
      if (e.key === "Escape") setSearching(false)
      else if (e.key === "/" && !/input|textarea|select/i.test(t.tagName) && !t.isContentEditable) { e.preventDefault(); setSearching(true) }
    }
    const down = (e: PointerEvent) => {
      const t = e.target as Node
      if (!topNav.current?.contains(t) && !bottom.current?.contains(t)) setSearching(false)
    }
    const open = () => setSearching(true) // e.g. the homepage's "Find a movie" buttons
    document.addEventListener("keydown", key)
    document.addEventListener("pointerdown", down)
    window.addEventListener("greenlight:search", open)
    return () => { document.removeEventListener("keydown", key); document.removeEventListener("pointerdown", down); window.removeEventListener("greenlight:search", open) }
  }, [])

  const close = () => setSearching(false)

  // Desktop: while searching, "Find a movie" becomes a search box and the other items shrink to icons.
  const topItem = (it: Item) => {
    if (!it.to) {
      return searching && desktop
        ? <div key={it.label} className="search-grow"><SearchBox autoFocus onPick={close} /></div>
        : <button key={it.label} onClick={() => setSearching(true)} className={topCls(false)}>{it.label}</button>
    }
    return (
      <NavLink key={it.label} to={it.to} title={it.label} aria-label={it.label} className={({ isActive }) => topCls(isActive)}>
        {searching ? <it.icon className="size-5" aria-hidden /> : it.label}
      </NavLink>
    )
  }

  const tabItem = (it: Item) => {
    const body = <><it.icon className="size-5" aria-hidden />{it.label}</>
    return it.to
      ? <NavLink key={it.label} to={it.to} onClick={close} className={({ isActive }) => tabCls(isActive && !searching)}>{body}</NavLink>
      : <button key={it.label} onClick={() => setSearching((s) => !s)} className={tabCls(searching)}>{body}</button>
  }

  return (
    <div className="flex min-h-dvh flex-col bg-background text-foreground">
      <header className="sticky top-0 z-40 border-b bg-background/85 backdrop-blur">
        <div className="mx-auto flex max-w-6xl items-center gap-x-10 px-4 py-3">
          <Link to="/" aria-label="Greenlight home" className="logo font-heading text-4xl leading-none tracking-wide"><span className="logo-green"><span className="logo-g">G</span>reen</span>light</Link>
          <nav ref={topNav} className="hidden items-center gap-7 text-sm md:flex">{ITEMS.map(topItem)}</nav>
        </div>
      </header>
      <main className="mx-auto w-full max-w-6xl flex-1 px-4 py-6">
        <Outlet />
      </main>
      <footer className="border-t px-4 py-6 pb-24 text-center text-xs text-muted-foreground md:pb-6">
        <p className="flex items-center justify-center gap-2">
          <img src="https://www.themoviedb.org/assets/2/v4/logos/v2/blue_short-8e7b30f73a4020692ccca9c88bafe5dcb6f8a62a4c6bc55cd9ba82bb2cd95f6c.svg" alt="TMDB" className="h-3" />
          This product uses the TMDB API but is not endorsed or certified by TMDB.
        </p>
      </footer>
      <div ref={bottom} className="fixed inset-x-0 bottom-0 z-40 border-t bg-background/95 pb-[env(safe-area-inset-bottom)] backdrop-blur md:hidden">
        {searching && !desktop && <div className="search-rise px-3 pt-3"><SearchBox dropUp autoFocus onPick={close} /></div>}
        <nav className="flex" aria-label="Pages">{ITEMS.map(tabItem)}</nav>
      </div>
    </div>
  )
}
