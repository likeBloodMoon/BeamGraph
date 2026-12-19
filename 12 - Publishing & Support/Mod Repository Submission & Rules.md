---
type: reference
system: packaging
researched: 2026-12-14
connects_to:
  - "[[Avoiding Overwrites & Mod Conflicts]]"
  - "[[Mod Licensing, EULA & Asset Rights]]"
  - "[[Packing & Shipping a Mod]]"
  - "[[BeamNG's Own Rules for Modders]]"
---
# Mod Repository Submission & Rules

<!-- beamgraph:status:start -->
> [!success] Checked: 23 statements, last on 2026-12-14
> 21 confirmed, 2 corrected after the check. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: not stated. The guidelines page has no version or date; the staff posts date from 2015 to 2023. Inline markers like [S1] point to the Sources list at the end of this note.

The official mod repository at beamng.com/resources is the "Mods" tab of the BeamNG site and the in-game Repository. Players can subscribe there and get updates automatically. Every upload is reviewed by hand before it goes public. Below are BeamNG's own rules for what you may upload, how a listing should look, how updates work, and what is rejected. It also covers the separate rules for posting mods in the forum's Mods section, which is the fallback for mods the repository will not accept. Before uploading, read [[Packing & Shipping a Mod]] and [[Avoiding Overwrites & Mod Conflicts]]. For the legal side, read [[Mod Licensing, EULA & Asset Rights]]. The game folder's own rule file says much the same; see [[BeamNG's Own Rules for Modders]].

## What a repository mod must be (Modding Guidelines)

- It works with no extra steps. Players install it by dropping the zip into `mods` or pressing the install button. It must use the correct folder structure. [S1]
- It is yours, or you have permission. You must be the author, or have permission to use other users' content. Copyrighted content, and other users' content without permission, is not allowed. [S1]
- Use a unique zip file name (adding your username is suggested) and unique file and part names. [S1]
- File names may only use `A-Z a-z 0-9 - _`, and must not contain a version number. [S1]
- Check before uploading that the mod does not print error messages to the console. [S1]
- Describe the mod in the overview and include at least two images where that makes sense. Add short usage notes if they are needed. Upload pictures only with the "Upload Images" button. [S1]
- Leave out unused files and readme files (use the overview instead), and keep the file size as small as possible. [S1]
- Do not copy a whole map or car just to add one detail. [S1]
- Do not spam lots of tiny mods; group them sensibly. [S1]
- Do not upload inappropriate content. [S1]
- For skins, textures and `materials.json` go in a subfolder. DDS textures are strongly recommended. Use a unique subfolder name and a unique "Global Skin" name. [S1]
- BeamNG keeps the right to approve only mods of a certain quality. Mods that are not kept working with the current game may get an "Outdated" tag or be archived. [S1]

## Uploading (staff guide)

This follows a staff guide from 2015, last edited 2017. The UI may have changed since, so treat these steps as a rough guide, not current rules. [S2]

1. While logged in, open the Mods page and click Add Resource.
2. Pick the category.
3. Fill in the title, description, version and tagline, and upload the zip. It must work when simply placed in `mods`.
4. Set tags and the support thread link. You can tick "Upload Resource Icon" to add a 96×96 thumbnail.
5. If your mod already has a forum thread, put the link in the description, and moderators will connect the two.

Current repository categories include Vehicles (e.g. Land), Props, Terrains/Levels/Maps, Scenarios, Skins, Sounds, User Interface Apps, License Plates, Track Builder, Automation, and Mods of Mods. [S3]

## Review and approval

- Moderators check every mod by hand before it goes public. This can take a few working days, and longer over weekends. [S1][S4]
- If your mod leaves "pending approval" without being published, you get a private message explaining what to fix. [S4]
- A staff member wrote in 2015 that reviewers test the mod themselves. They look for errors and broken content and may fix small problems themselves. Obviously low-effort mods are less likely to be approved. [S5] This is an old forum reply, not a current policy statement.
- The packing and overwriting help pages are written for authors sent there by a moderator. Bad packing and overwriting game files are common reasons for rejection. [S6][S7]
- BeamNG's mod-support hours are Monday to Friday, 10:00 to 15:00 CET. They aim to answer within 1 to 2 working days. [S4]
- If BeamNG asks you to fix bugs, you must do so for the mod to be published on their site (EULA §11.7). [S8]

## Updating a mod

- Use the blue Post resource update button on your mod's page. [S1]
- Keep exactly the same zip file name. The new file then replaces the old one for players, instead of both being installed side by side. [S1]
- Increase the version number (for example 0.1 to 0.2) and summarise what changed. [S1]
- Players who subscribed get updates automatically. [S9]

## Ripped, ported and third-party content

- The repository guidelines ban copyrighted content and other users' content without permission. [S1]
- The forum rules ban content published without the author's explicit permission. [S10]
- The forum Mods-section rules (staff, updated January 2023) apply to mods posted as threads instead of repository uploads [S11]:
  - The uploader is fully responsible for what they post, and needs all permissions and credits for content they did not make.
  - Using assets from other sources without credit gets the thread removed. Credit is required whether or not the asset was modified.
  - Using credited assets from other sources is the uploader's own risk. The thread is removed if the copyright holder files a claim.
  - Using assets from other community users needs their explicit permission first.
  - Deliberately false credits count as stealing.
  - Do not open a thread for a downloaded 3D model with little or no work done, or for a model you have only just started.
  - Downloads may be forum attachments or file-host links. Links to third-party mod websites are not allowed unless an admin agrees.
- On reusing BeamNG's own assets outside the game, a BeamNG Team member said in 2022 that it depends on the case and you should contact BeamNG's licensing team. [S12]

## Common mistakes

- Putting a version number in the zip name, or changing the zip name in an update. [S1]
- Adding a readme file instead of using the overview. [S1]
- Uploading with console errors. [S1]
- Uploading an Automation `.car` file. [S4]
- Uploading content you have no permission to use. [S1][S11]

## For AI agents

- Check the zip name against `^[A-Za-z0-9_-]+\.zip$`, and make sure it has no version-like suffix (`_v1`, `1.2`).
- Remove `readme*`, `*.txt` notes, `.blend`/`.psd` sources and any other unused files from the package.
- Keep the zip name the same across updates, and remind the user to raise the repository "Version" field.
- Write the description in the listing text, and ask the user for at least 2 in-game screenshots.
- If the mod has assets the user did not make, ask where they came from and whether there is permission. Do not prepare a repository upload for ripped game models.
- Ask the user to check the console for errors after a clean load before uploading: launch with `-userpath <fresh folder>` holding only this mod, or disable every other mod in the Mods Manager. (Safe Mode loads no mods at all, so it cannot test one.)

## Unconfirmed

- Mod IDs. Repository URLs contain a number (e.g. `resources/<slug>.<id>/`), but no official page explains how this number relates to anything inside the mod or game.
- Size limits. No current official maximum upload size was found. The only mentions are 2013 forum posts.
- AI-generated content. The web Modding Guidelines have no rule on it. A 2026 forum thread asking for AI tags had no staff reply. The game's own `NOTE_FOR_MODDERS.md` (0.40.6.0) says generated content based on copyrighted brands, models or textures does not pass approval without the owner's permission [S13]. Nothing official covers other AI content.

## Sources
- [S1] Modding Guidelines: https://www.beamng.com/game/support/policies/modding-guidelines/ (official)
- [S2] Uploading mods to the Repository (Nadeox1, BeamNG Team): https://www.beamng.com/threads/uploading-mods-to-the-repository.16555/ (staff-post)
- [S3] Mods (repository index): https://www.beamng.com/resources/ (official)
- [S4] Mod Support: https://documentation.beamng.com/modding/mod-support/ (official)
- [S5] The mod review process (Nadeox1 reply, 2015): https://beamng.com/threads/the-mod-review-process.16902 (staff-post)
- [S6] Correctly packing mods: https://documentation.beamng.com/modding/mod-support/mod_packing/ (official)
- [S7] Overwriting game files issues: https://documentation.beamng.com/modding/mod-support/overwritting/ (official)
- [S8] EULA: https://www.beamng.com/game/support/policies/eula/ (official)
- [S9] How to install mods: https://documentation.beamng.com/tutorials/mods/installing-mods/ (official)
- [S10] Forum Rules: https://www.beamng.com/game/support/policies/forum-rules/ (official)
- [S11] Mods Section Rules – Updated January 2023 (Nadeox1, BeamNG Team): https://www.beamng.com/threads/61804 (staff-post)
- [S12] What is BeamNG's stance in terms of the use of their assets? (Leeloo, BeamNG Team, 2022): https://www.beamng.com/threads/what-is-beamngs-stance-in-terms-of-the-use-of-their-assets.84563/ (staff-post)
- [S13] `NOTE_FOR_MODDERS.md` in the game folder root (seen in 0.40.6.0): install file, summarised in [[BeamNG's Own Rules for Modders]] (install)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 2 partly right, 21 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Upload flow: Add Resource, choose category, set title/description/version/tagline, upload zip, tags, optional 96x96 icon. ([BeamNG staff (forum)](https://www.beamng.com/threads/uploading-mods-to-the-repository.16555/))
- Reviewers test mods themselves, may fix quick issues, and low-effort mods are less likely approved. ([BeamNG staff (forum)](https://beamng.com/threads/the-mod-review-process.16902))

**Confirmed**

- Repository mods must work just by dropping the zip into mods or pressing install. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Uploader must be author or have permission; copyrighted or others' content without permission is not allowed. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Mod file names may only use A-Z, a-z, 0-9, - and _, and must not include a version number. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Listings need an overview description and at least two images where applicable, uploaded via 'Upload Images'. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- No readme files, no unused files; minimise file size. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Check for console errors before uploading. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Do not upload many simple mods separately or copy a whole map/car to add one detail. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Skins need textures and materials.json in a subfolder, DDS textures recommended, unique subfolder and Global Skin names. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Outdated mods may receive an Outdated tag or be archived; BeamNG may approve only mods of certain quality. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Updates use 'Post resource update', the exact same zip filename, an incremented version and a change summary. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Changing the zip name on update makes old and new versions coexist instead of replacing. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Repository categories include Vehicles/Land, Props, Terrains Levels Maps, Scenarios, Skins, Sounds, UI Apps, License Plates, Track Builder, Automation, Mods of Mods. ([official docs](https://www.beamng.com/resources/))
- All submissions are manually reviewed, which can take a few working days; rejected authors get a private message. ([official docs](https://documentation.beamng.com/modding/mod-support/))
- Official mod support hours are Mon-Fri 10:00-15:00 CET with 1-2 working day response target. ([official docs](https://documentation.beamng.com/modding/mod-support/))
- Subscribed repository mods receive automatic updates. ([official docs](https://documentation.beamng.com/tutorials/mods/installing-mods/))
- Forum rules prohibit content published without the author's explicit permission. ([official docs](https://www.beamng.com/game/support/policies/forum-rules/))
- Forum Mods-section: credits required for all external assets (modified or not); uncredited assets get threads removed; community assets need explicit prior permission. ([BeamNG staff (forum)](https://www.beamng.com/threads/61804))
- Forum Mods-section: credited external assets are at uploader's risk and removed on copyright claim; deliberate wrong credits treated as stealing. ([BeamNG staff (forum)](https://www.beamng.com/threads/61804))
- Forum Mods-section: links to third-party mod websites are not allowed without admin approval. ([BeamNG staff (forum)](https://www.beamng.com/threads/61804))
- BeamNG staff said reuse of BeamNG assets elsewhere is case by case via the licensing team. ([BeamNG staff (forum)](https://www.beamng.com/threads/what-is-beamngs-stance-in-terms-of-the-use-of-their-assets.84563/))
- No official documentation found explaining repository mod IDs, upload size limits, or AI-content policy. ([official docs](https://beamng.com/game/support/policies/modding-guidelines/))

<!-- beamgraph:sources:end -->
