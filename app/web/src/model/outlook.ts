// Coming soon: combine "makes money" (A10 model) and "people like it" (worth-seeing side study) into one label.
// Worth seeing is rarer (about a third of wide releases), so its "likely" line sits lower than money's.
export const MONEY_LIKELY = 0.5
export const WORTH_LIKELY = 0.4
/** Signal-light cuts and words for the "people like it" meter (worth base rate ~33%) */
export const WORTH_CUTS: [number, number] = [0.2, WORTH_LIKELY]
export const WORTH_WORDS: [string, string, string] = ["unlikely", "maybe", "likely liked"]

export type Outlook = { label: string; tone: "good" | "money" | "liked" | "long" }

export function outlook(money: number, worth: number): Outlook {
  const m = money >= MONEY_LIKELY, w = worth >= WORTH_LIKELY
  return m && w ? { label: "Crowd-pleaser and money-maker", tone: "good" }
    : m ? { label: "Money, not love", tone: "money" }
    : w ? { label: "Loved, not lucrative", tone: "liked" }
    : { label: "Long shot", tone: "long" }
}

/** The worth model was trained on wide releases (600+ theaters). */
export const notWide = (expectedWide?: string) => !!expectedWide && expectedWide.toLowerCase().startsWith("no")
