// Adapted from the example configuration of Quartz 4 (https://github.com/jackyzha0/quartz),
// MIT License, Copyright (c) 2021 jackyzha0. BeamGraph changes: MIT, see LICENSE.
import { PageLayout, SharedLayout } from "./quartz/cfg"
import * as Component from "./quartz/components"

const REPO = "https://github.com/likeBloodMoon/BeamGraph"

// Sidebar: "01 - JBeam & Physics" is shown as "JBeam & Physics", kept in folder-number order.
const explorer = Component.Explorer({
  title: "Notes",
  folderDefaultState: "collapsed",
  mapFn: (node) => {
    node.displayName = node.displayName.replace(/^\d+\s*-\s*/, "")
  },
  sortFn: (a, b) => {
    if (a.isFolder !== b.isFolder) return a.isFolder ? -1 : 1
    return a.slugSegment.localeCompare(b.slugSegment, undefined, { numeric: true, sensitivity: "base" })
  },
  order: ["filter", "sort", "map"],
})

// The whole vault, drawn large on the home page.
const homeGraph = Component.Graph({
  localGraph: {
    depth: -1,
    scale: 1.1,
    repelForce: 1.5,
    centerForce: 0.25,
    linkDistance: 80,
    fontSize: 0.55,
    opacityScale: 1.3,
    showTags: false,
    focusOnHover: true,
    enableRadial: false,
  },
  globalGraph: { depth: -1, showTags: false, focusOnHover: true, enableRadial: true },
})

const pageGraph = Component.Graph({
  localGraph: { depth: 2, showTags: false, focusOnHover: true },
  globalGraph: { depth: -1, showTags: false, focusOnHover: true, enableRadial: true },
})

const isHome = (page: { fileData: { slug?: string } }) => page.fileData.slug === "index"

export const sharedPageComponents: SharedLayout = {
  head: Component.Head(),
  header: [],
  afterBody: [],
  footer: Component.Footer({
    links: {
      GitHub: REPO,
      "Report a mistake": REPO + "/issues",
      Changelog: REPO + "/blob/main/CHANGELOG.md",
    },
  }),
}

export const defaultContentPageLayout: PageLayout = {
  beforeBody: [
    Component.ConditionalRender({ component: Component.Breadcrumbs(), condition: (page) => !isHome(page) }),
    Component.ArticleTitle(),
    Component.ConditionalRender({ component: Component.ContentMeta(), condition: (page) => !isHome(page) }),
    Component.ConditionalRender({ component: homeGraph, condition: isHome }),
  ],
  left: [
    Component.PageTitle(),
    Component.MobileOnly(Component.Spacer()),
    Component.Search(),
    explorer,
  ],
  right: [
    Component.ConditionalRender({ component: pageGraph, condition: (page) => !isHome(page) }),
    Component.DesktopOnly(Component.TableOfContents()),
    Component.Backlinks(),
  ],
}

export const defaultListPageLayout: PageLayout = {
  beforeBody: [Component.Breadcrumbs(), Component.ArticleTitle(), Component.ContentMeta()],
  left: [
    Component.PageTitle(),
    Component.MobileOnly(Component.Spacer()),
    Component.Search(),
    explorer,
  ],
  right: [],
}
