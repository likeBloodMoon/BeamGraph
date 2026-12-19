---
type: reference
system: packaging
researched: 2026-12-14
connects_to:
  - "[[Avoiding Overwrites & Mod Conflicts]]"
  - "[[Mod Repository Submission & Rules]]"
  - "[[BeamNG's Own Rules for Modders]]"
---
# Mod Licensing, EULA & Asset Rights

<!-- beamgraph:status:start -->
> [!success] Checked: 18 statements, last on 2026-12-14
> 17 confirmed, 1 corrected after the check. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: not stated (EULA and policy pages are not tied to a game version). Inline markers like [S1] point to the Sources list at the end of this note.

This note covers what BeamNG's legal texts say about making and sharing mods: what the EULA lets you do with the game's files, what rights you give BeamNG when you upload, which official code you may reuse, and when you need permission. It is a plain summary of the official texts and is not legal advice. Read the linked pages yourself before acting on it. For the repository rules that come from these terms, see [[Mod Repository Submission & Rules]]. The game also ships its own short rule file, summarised in [[BeamNG's Own Rules for Modders]]; its content-rights rule agrees with this page.

## What the EULA says about modding

- The licence does not let you change the game's source code or build parts of the game into another work, except where the modding guidelines allow it (EULA §3.3). [S1]
- The ban on reverse engineering or decompiling explicitly says that modding the game's content files is not reverse engineering (§4.2). [S1]
- Modding is allowed only as the modding guidelines permit (§4.2). The EULA points to the guidelines by link to define what modding is permitted (§3.3, §4.2), so breaking them may also mean acting outside the licence. That is a reading of the text, not something the EULA states. [S1][S2]
- Without permission you may not copy or distribute the Software or parts of it beyond what the EULA allows (§4.1/§4.2), and you may not use the Software or any part of it commercially (§4.2). [S1]
- You may not remove or change BeamNG logos in the game's interface. A UI skin may show your own logo only if BeamNG's logo stays at least the same size (§4.2). [S1]
- BeamNG may change the game in ways that stop older content from working (§2.3). Keeping user content working is the creator's job, not BeamNG's (§11.8). [S1]

## User Generated Content (EULA §11)

- Mods, skins, textures and replays all count as "User Generated Content" (§11.1). [S1]
- You keep ownership of your UGC, assuming you have the rights to it. Uploading or sharing it on beamng.com or BeamNG services gives BeamNG a worldwide, royalty-free, perpetual, irrevocable, non-exclusive, sublicensable licence to use, copy, distribute, modify and make derivative works from it (§11.2). [S1]
- If BeamNG sells your UGC or adds it to the game, it will pay the creator and make a separate licence agreement (§11.2). [S1]
- You waive your moral rights towards BeamNG for content you give them (§11.3). [S1]
- You should not set special usage terms or licence fees for UGC distributed or promoted on beamng.com and BeamNG services (§11.4). [S1]
- Sharing UGC anywhere on the internet means you accept that other users may use, copy and archive it and make derivative works (§11.5). BeamNG will not enforce your rights against other users; you must deal with disputes yourself (§11.6). [S1]
- To have your mod published on BeamNG's site you must fix bugs when BeamNG asks. You can remove your content at any time, but people who already have a copy keep their rights (§11.7). [S1]
- BeamNG may modify, re-upload or take down UGC without notice (§11.9). [S1]
- You promise your UGC does not infringe anyone else's rights or break any law, and you indemnify BeamNG if it does (§11.10). [S1]

## Picking a licence and reusing other people's work

- BeamNG's docs recommend choosing a licence for your mod. Work you made entirely yourself can go under any licence you like, as far as your own rights go. They advise naming an explicit licence instead of saying "public domain", which does not exist legally everywhere. [S3]
- For mods listed on beamng.com the EULA adds two terms. §11.4: creators "should not setup special usage terms or license fees" for UGC distributed or advertised within beamng.com and BeamNG services. §11.5: anyone who shares UGC on the internet accepts that other users may use, copy and archive it and create derivative works. A licence that matches these terms (a permissive licence, or bCDDL for code based on BeamNG's) fits a repository listing. A restrictive licence (no re-uploads, no derivatives, non-commercial only) is in tension with §11.4 and §11.5 there; how the two interact has not been tested. This is a reading of the text, not legal advice. [S1]
- For anything you did not make from scratch, check its original licence and follow it. If its terms don't fit your plans, get explicit permission or use different assets. BeamNG can consider your mod for the repository when it respects licences and the law. [S3]
- Much of BeamNG's official source code is released under the open-source bCDDL licence. You may copy or modify it in your mod as long as you follow bCDDL. [S3] The protocols page names `lua/vehicle/protocols/*.lua` as an example: you may copy and modify them and redistribute the result under bCDDL or a compatible licence. [S4]
- bCDDL v1.1 §3.1: Covered Software you distribute must be available in Source Code form, only under bCDDL, with a copy of the licence included. For Lua shipped as plain source that means keeping it under bCDDL with the licence text; compiled or obfuscated forms must come with the source as well. Your own separate files may use other licences (see the licence text on larger works). [S5]
- The documented bCDDL permission covers source code. The docs found do not say that official meshes, textures or sounds are under bCDDL. For reusing BeamNG assets outside BeamNG (for example in other games), a BeamNG Team member said in 2022 that it is decided case by case through BeamNG's licensing team. [S3][S6]

## Trademarks

- BeamNG's trademark guidelines let others use BeamNG's *word* marks to refer to its products. The logos are not covered by this. [S7]
- You may not put BeamNG trademarks into your own product names, logos, company names or domains, or use marks that could be confused with them. [S7]

## Common mistakes

- Treating "free mod" as permission to reuse game rips or other modders' work. The guidelines and forum rules require permission. [S2][S8]
- Releasing with no stated licence when you want others to be allowed to reuse your work outside BeamNG's community (inside it, §11.5 already lets other users reuse shared UGC). [S1][S3]
- Copying official Lua without keeping bCDDL terms and source availability. [S4][S5]
- Adding paid or special usage terms to a listing hosted on beamng.com. [S1]

## For AI agents

- When you copy or adapt official `.lua` code into a mod, keep a bCDDL notice, include the licence text (or a link to https://beamng.com/bCDDL-1.1.txt), and keep the source readable. Do not obfuscate it.
- Do not put extracted official meshes, textures or sounds into a mod meant to be shared outside BeamNG. Inside a BeamNG mod, reference official assets by path where possible instead of copying them (see [[Avoiding Overwrites & Mod Conflicts]]).
- Ask the user to name a licence for their own work, and add a LICENSE note to the repository listing text (the guidelines say no readme files inside the zip). For a beamng.com listing, suggest only permissive or bCDDL-compatible terms (EULA §11.4 and §11.5); mention that this is not legal advice.
- If the mod contains third-party assets, record where each came from and whether there is permission. Stop before publishing if permission is missing.
- Do not name the mod or its branding after BeamNG trademarks.

## Unconfirmed

- Whether a LICENSE file inside the zip counts as a disallowed "readme". The guidelines ban readmes and unused files but do not mention licence files.
- Which official non-code assets (if any) are under bCDDL. The pages checked do not say.

## Sources
- [S1] End User License and Warranty Agreement: https://www.beamng.com/game/support/policies/eula/ (official)
- [S2] Modding Guidelines: https://www.beamng.com/game/support/policies/modding-guidelines/ (official)
- [S3] Protecting your mods: https://documentation.beamng.com/modding/programming/legal/ (official)
- [S4] Protocols: https://documentation.beamng.com/modding/protocols/ (official)
- [S5] bCDDL v1.1 licence text: https://beamng.com/bCDDL-1.1.txt (official)
- [S6] What is BeamNG's stance in terms of the use of their assets? (Leeloo, BeamNG Team, 2022): https://www.beamng.com/threads/what-is-beamngs-stance-in-terms-of-the-use-of-their-assets.84563/ (staff-post)
- [S7] Trademark Usage Guidelines: https://www.beamng.com/game/support/policies/trademark-guidelines/ (official)
- [S8] Forum Rules: https://www.beamng.com/game/support/policies/forum-rules/ (official)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 1 partly right, 17 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- bCDDL 1.1 §3.1 requires distributing source form under bCDDL and including a copy of the licence. ([official docs](https://beamng.com/bCDDL-1.1.txt)). **Correction:** §3.1: Covered Software you distribute must be available in Source Code form, only under bCDDL, with a copy of the licence. For Lua shipped as plain source that means keeping it under bCDDL with the licence text; compiled or obfuscated forms need the source too. Your own separate files may use other licences.

**Confirmed**

- EULA §3.3: license does not permit modifying source or integrating game parts into other works except as permitted by modding guidelines. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- EULA §4.2: modding content files is not reverse engineering; modding allowed only as permitted by guidelines. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- EULA §4.2 forbids commercial exploitation of the Software or its parts without written approval. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- EULA §4.2: UI skins may show own logos only if BeamNG logos stay at least the same size. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- UGC (mods, skins, textures etc.) stays the creator's but grants BeamNG a broad perpetual sublicensable licence when shared on BeamNG services. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- If BeamNG sells or integrates UGC, it compensates creators with a separate agreement. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- Users should not set special usage terms or licence fees for UGC distributed on beamng.com. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- Sharing UGC online means other users may use, copy, archive and derive; BeamNG won't enforce creator rights. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- Creators must fix bugs on request to be published; removal doesn't revoke existing copies; BeamNG may take down UGC. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- Creators are responsible for keeping UGC up to date; BeamNG need not fix broken UGC. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- Creators warrant UGC doesn't infringe rights and indemnify BeamNG. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- BeamNG advises choosing an explicit licence; public domain does not exist in all jurisdictions. ([official docs](https://documentation.beamng.com/modding/programming/legal/))
- For non-original assets you must comply with original licence or get explicit permission; this enables repository consideration. ([official docs](https://documentation.beamng.com/modding/programming/legal/))
- Much official BeamNG source code is under the open-source bCDDL; you may reuse it in mods under bCDDL terms. ([official docs](https://documentation.beamng.com/modding/programming/legal/))
- Official lua/vehicle/protocols/*.lua are bCDDL and may be copied, modified and redistributed under bCDDL or compatible licence. ([official docs](https://documentation.beamng.com/modding/protocols/))
- Trademark guidelines allow referential use of BeamNG word marks but not logos; marks may not be incorporated into own product names. ([official docs](https://www.beamng.com/game/support/policies/trademark-guidelines/))
- Whether official non-code assets are bCDDL, or whether a LICENSE file counts as a disallowed readme, is not documented. ([official docs](https://documentation.beamng.com/modding/programming/legal/))

<!-- beamgraph:sources:end -->
