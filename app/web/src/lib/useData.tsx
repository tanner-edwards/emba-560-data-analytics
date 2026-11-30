import { createContext, useContext, useEffect, useState, type ReactNode } from "react"
import { type AppData, loadData } from "./data"

const Ctx = createContext<AppData | null>(null)

export function DataProvider({ children }: { children: ReactNode }) {
  const [data, setData] = useState<AppData | null>(null)
  const [error, setError] = useState<string | null>(null)
  useEffect(() => {
    loadData().then(setData, (e: Error) => setError(e.message))
  }, [])
  if (error) return <p className="p-8 text-destructive">Couldn't load the app data: {error}</p>
  if (!data) return <p className="p-8 text-muted-foreground">Loading the box office…</p>
  return <Ctx.Provider value={data}>{children}</Ctx.Provider>
}

export function useData(): AppData {
  const d = useContext(Ctx)
  if (!d) throw new Error("useData outside DataProvider")
  return d
}
