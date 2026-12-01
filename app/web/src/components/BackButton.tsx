import { useLocation, useNavigate } from "react-router-dom"

/** "← Back" to wherever the user came from; falls back to a page when they landed here directly (shared link, refresh). */
export function BackButton({ fallback = "/explore", label = "Back" }: { fallback?: string; label?: string }) {
  const navigate = useNavigate()
  const { key } = useLocation()
  const hasHistory = key !== "default" // react-router gives the first entry of a session the key "default"
  return (
    <button onClick={() => (hasHistory ? navigate(-1) : navigate(fallback))}
      className="inline-flex items-center gap-1 text-sm text-muted-foreground hover:text-foreground">
      ← {label}
    </button>
  )
}
