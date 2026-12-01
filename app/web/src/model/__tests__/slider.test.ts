import { readFileSync } from "node:fs"
import { describe, expect, it } from "vitest"
import { backing, mixOf, scoreMix, type SliderData } from "@/lib/slider"

const d = JSON.parse(readFileSync(new URL("../../../public/data/slider.json", import.meta.url), "utf8")) as SliderData

describe("money <-> worth slider", () => {
  it("scores every recipe like the notebook, for every director level", () => {
    let worst = 0
    for (const r of d.recipes) for (const dir of Object.keys(d.directors)) {
      const s = scoreMix(d, mixOf(r), dir)
      worst = Math.max(worst, Math.abs(s.worth - r.scores[dir].p_worth), Math.abs(s.money - r.scores[dir].p_money))
    }
    expect(worst).toBeLessThan(1e-4) // exported scores are rounded to 4 places
  })
  it("counts each recipe's real films", () => {
    for (const r of d.recipes) expect(backing(d, mixOf(r))).toBe(r.films)
  })
})
