import { readFileSync } from "node:fs"
import { resolve } from "node:path"
import { describe, expect, it } from "vitest"
import { score, type Model, type ModelInputs } from "../score"

const model: Model = JSON.parse(readFileSync(resolve(__dirname, "../../../public/data/model.json"), "utf8"))
const fixture: { x: ModelInputs; p: number }[] = JSON.parse(readFileSync(resolve(__dirname, "parity_fixture.json"), "utf8"))

describe("TS scorer matches sklearn", () => {
  it(`agrees within 1e-6 on ${fixture.length} films`, () => {
    const worst = Math.max(...fixture.map((f) => Math.abs(score(model, f.x) - f.p)))
    expect(worst).toBeLessThan(1e-6)
  })

  it("handles blanks and unknown categories like training", () => {
    const p = score(model, { fin_budget: 20e6, primary_genre: "Western", mpaa_rating: null, distributor_group: "Blank" })
    expect(p).toBeGreaterThan(0)
    expect(p).toBeLessThan(1)
  })
})
