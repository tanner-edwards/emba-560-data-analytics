import { Link, NavLink, Outlet } from "react-router-dom"
import { SearchBox } from "./SearchBox"

const nav = ({ isActive }: { isActive: boolean }) => (isActive ? "text-foreground" : "text-muted-foreground hover:text-foreground")

export function Layout() {
  return (
    <div className="flex min-h-dvh flex-col bg-background text-foreground">
      <header className="sticky top-0 z-40 border-b bg-background/85 backdrop-blur">
        <div className="mx-auto flex max-w-6xl flex-wrap items-center gap-x-6 gap-y-2 px-4 py-3">
          <Link to="/" className="flex items-center gap-3 font-heading text-4xl leading-none tracking-wide"><span className="logo-lamp" aria-hidden />Greenlight</Link>
          <nav className="flex gap-4 text-sm">
            <NavLink to="/explore" className={nav}>Explore the data</NavLink>
            <NavLink to="/build" className={nav}>Build a movie</NavLink>
            <NavLink to="/coming-soon" className={nav}>Coming soon</NavLink>
            <NavLink to="/worth-or-money" className={nav}>Worth or money</NavLink>
          </nav>
          <div className="w-full sm:ml-auto sm:w-auto sm:flex-1 sm:max-w-md"><SearchBox /></div>
        </div>
      </header>
      <main className="mx-auto w-full max-w-6xl flex-1 px-4 py-6">
        <Outlet />
      </main>
      <footer className="border-t px-4 py-6 text-center text-xs text-muted-foreground">
        <p className="flex items-center justify-center gap-2">
          <img src="https://www.themoviedb.org/assets/2/v4/logos/v2/blue_short-8e7b30f73a4020692ccca9c88bafe5dcb6f8a62a4c6bc55cd9ba82bb2cd95f6c.svg" alt="TMDB" className="h-3" />
          This product uses the TMDB API but is not endorsed or certified by TMDB.
        </p>
      </footer>
    </div>
  )
}
