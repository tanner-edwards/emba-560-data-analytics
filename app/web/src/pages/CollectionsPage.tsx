import { CollectionRows } from "@/components/CollectionRows"
import { ExploreTabs } from "@/components/ExploreTabs"

/** /explore/collections: ready-made lists to browse; each opens its own data view. */
export function CollectionsPage() {
  return (
    <div className="space-y-6">
      <ExploreTabs />
      <div>
        <h1 className="font-heading text-5xl leading-none">Collections</h1>
        <p className="max-w-2xl text-sm text-muted-foreground">Ready-made lists to browse. Open one to see the numbers behind it.</p>
      </div>
      <CollectionRows />
    </div>
  )
}
