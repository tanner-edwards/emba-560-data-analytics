import { NavLink } from "react-router-dom"

const tab = ({ isActive }: { isActive: boolean }) =>
  `rounded-md px-4 py-1.5 text-sm transition ${isActive ? "bg-primary text-primary-foreground" : "text-muted-foreground hover:text-foreground"}`

/** "The data" | "Collections" switch at the top of the Explore section. */
export function ExploreTabs() {
  return (
    <nav className="inline-flex gap-1 rounded-lg border p-1" aria-label="Explore sections">
      <NavLink to="/explore" end className={tab}>The data</NavLink>
      <NavLink to="/explore/collections" className={tab}>Collections</NavLink>
    </nav>
  )
}
