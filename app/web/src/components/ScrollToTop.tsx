import { useEffect } from "react"
import { useLocation, useNavigationType } from "react-router-dom"

/** New page = start at the top. Back/forward (POP) is left alone so the browser can return you to where you were. */
export function ScrollToTop() {
  const { pathname, search } = useLocation()
  const type = useNavigationType()
  useEffect(() => {
    if (type !== "POP") window.scrollTo(0, 0)
  }, [pathname, search, type])
  return null
}
