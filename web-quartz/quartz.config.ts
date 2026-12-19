// Adapted from the example configuration of Quartz 4 (https://github.com/jackyzha0/quartz),
// MIT License, Copyright (c) 2021 jackyzha0. BeamGraph changes: MIT, see LICENSE.
import { QuartzConfig } from "./quartz/cfg"
import * as Plugin from "./quartz/plugins"

const config: QuartzConfig = {
  configuration: {
    pageTitle: "BeamGraph",
    pageTitleSuffix: " · BeamNG.drive modding notes",
    enableSPA: true,
    enablePopovers: true,
    analytics: null,
    locale: "en-US",
    baseUrl: "likebloodmoon.github.io/BeamGraph",
    ignorePatterns: ["private", "templates", ".obsidian", "_ref", "agent-pack", "scripts", "web-quartz", "dist"],
    defaultDateType: "modified",
    theme: {
      fontOrigin: "googleFonts",
      cdnCaching: true,
      typography: {
        header: "Inter",
        body: "Inter",
        code: "IBM Plex Mono",
      },
      colors: {
        lightMode: {
          light: "#0f1115",
          lightgray: "#23262d",
          gray: "#6b7280",
          darkgray: "#c9ccd3",
          dark: "#eceef2",
          secondary: "#f08a3c",
          tertiary: "#9aa3b2",
          highlight: "rgba(240, 138, 60, 0.10)",
          textHighlight: "#f08a3c33",
        },
        darkMode: {
          light: "#0f1115",
          lightgray: "#23262d",
          gray: "#6b7280",
          darkgray: "#c9ccd3",
          dark: "#eceef2",
          secondary: "#f08a3c",
          tertiary: "#9aa3b2",
          highlight: "rgba(240, 138, 60, 0.10)",
          textHighlight: "#f08a3c33",
        },
      },
    },
  },
  plugins: {
    transformers: [
      Plugin.FrontMatter(),
      Plugin.CreatedModifiedDate({ priority: ["frontmatter", "git", "filesystem"] }),
      Plugin.SyntaxHighlighting({
        theme: { light: "github-dark", dark: "github-dark" },
        keepBackground: false,
      }),
      Plugin.ObsidianFlavoredMarkdown({ enableInHtmlEmbed: false }),
      Plugin.GitHubFlavoredMarkdown(),
      Plugin.TableOfContents(),
      Plugin.CrawlLinks({ markdownLinkResolution: "shortest" }),
      Plugin.Description(),
    ],
    filters: [Plugin.RemoveDrafts()],
    emitters: [
      Plugin.AliasRedirects(),
      Plugin.ComponentResources(),
      Plugin.ContentPage(),
      Plugin.FolderPage(),
      Plugin.TagPage(),
      Plugin.ContentIndex({ enableSiteMap: true, enableRSS: true }),
      Plugin.Assets(),
      Plugin.Static(),
      Plugin.NotFoundPage(),
    ],
  },
}

export default config
