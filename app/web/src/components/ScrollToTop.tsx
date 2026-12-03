import { useEffect, useRef } from "react"
import { useLocation, useNavigationType } from "react-router-dom"

// Scroll handling for page changes:
// - new page (link click): start at the top
// - filter change that rewrites the URL in place: don't move
// - Back / Forward: return to where you were on that page. Pages load data and lazy chunks, so the target spot
//   may not exist yet; keep trying for a short while until the page is tall enough.
const KEY = "scroll-positions"
const read = (): Record<string, number> => { try { return JSON.parse(sessionStorage.getItem(KEY) ?? "{}") } catch { return {} } }
const write = (k: string, y: number) => { try { sessionStorage.setItem(KEY, JSON.stringify({ ...read(), [k]: y })) } catch { /* storage off: fine */ } }

export function ScrollToTop() {
  const { key, pathname, search } = useLocation()
  const type = useNavigationType()
  // Updated during render, so it already points at the new page while the old page's scroll listener is still
  // attached. The old listener then ignores the scroll jump caused by swapping in a shorter page, instead of
  // saving that clamped spot over the real one.
  const current = useRef(key)
  current.current = key

  useEffect(() => { if ("scrollRestoration" in history) history.scrollRestoration = "manual" }, [])

  // Remember this entry's position as you scroll.
  useEffect(() => {
    let raf = 0
    const save = () => {
      cancelAnimationFrame(raf)
      raf = requestAnimationFrame(() => { if (current.current === key) write(key, window.scrollY) })
    }
    window.addEventListener("scroll", save, { passive: true })
    return () => { window.removeEventListener("scroll", save); cancelAnimationFrame(raf) }
  }, [key])

  useEffect(() => {
    if (type === "PUSH") { window.scrollTo(0, 0); return }
    // REPLACE = same page, URL tweaked (e.g. an Explore filter): stay put, and remember the spot under the new entry
    if (type === "REPLACE") { write(key, window.scrollY); return }
    const y = read()[key] ?? 0
    let tries = 0, raf = 0
    const go = () => {
      window.scrollTo(0, y)
      if (Math.abs(window.scrollY - y) > 2 && tries++ < 90) raf = requestAnimationFrame(go) // ~1.5s
    }
    go()
    return () => cancelAnimationFrame(raf)
  }, [key, pathname, search, type])

  return null
}
