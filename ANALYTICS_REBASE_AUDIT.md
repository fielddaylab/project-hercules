# analytics -> develop rebase audit (card 1930794554781336797, C1)

Step 1 audit findings (recorded before touching any code):

## USING_OGDLOG
- `ProjectSettings/ProjectSettings.asset` has `scriptingDefineSymbols: {}` on BOTH
  `origin/analytics` and `origin/develop` (line 743 on each). Neither branch adds the
  define at project level.
- `Assets/FieldDay/FieldDay.Core.asmdef` contains a `versionDefines` entry:
  package `com.fieldday.opengamedata-unity`, expression `1.0.6`, define `USING_OGDLOG`.
  With the logger package present (develop pins 1.0.11 >= 1.0.6), `USING_OGDLOG` is
  auto-defined for the FieldDay.Core assembly, so `Assets/FieldDay/Sys/Data/OGDExtensions.cs`
  compiles its wrapper surface IN (it is not compiled out).
- `Assets/Code/Analytics/Logging.cs` (analytics branch) does NOT use the OGDExtensions
  wrapper at all: it constructs and calls `OGDLog`/`OGDLogConsts` directly (namespace `OGD`)
  with no `#if USING_OGDLOG` guards. It routes around the wrapper, so its log calls cannot
  be silently compiled out regardless of project defines.
- `Assets/Code` has no asmdef of its own (predefined Assembly-CSharp); the FieldDay.Core
  versionDefine does not propagate there, which is irrelevant because Logging.cs needs no
  define. No other file in the repo references `OGDExtensions`/`JsonScope` outside
  `OGDExtensions.cs` itself.
- Logger pin: develop `Packages/manifest.json` pins `com.fieldday.opengamedata-unity` at
  1.0.11; analytics pins 1.0.13. Per the card, the pin STAYS at 1.0.11 on the rebase;
  the analytics 1.0.13 bump (commit 4b8e8951 "update config for analytics branch") must be
  reverted during conflict resolution. Wire format stays v0.1.

## Scene conflict scope
- Scene files changed on analytics (vs merge-base 5c1c1ab5):
  - Assets/Scenes/Observatory/Observatory_LogicAndScript.unity
  - Assets/Scenes/Prelude/Prelude_Assets.unity
  - Assets/Scenes/Prelude/TitleScreen_Logic.unity
- Scene files changed on develop since the merge-base: NONE. The only develop-side commits
  (3: 918af0a8, 2f73fbfa, 61f73564 / PR #21) touch .github/workflows/build-webgl.yml,
  .gitmodules and Assets/WebGLTemplates/FieldDay/* only.
- Zero file-path overlap between the two sides, so no textual conflicts (code or scenes)
  are expected during the rebase. The card's predicted Observatory/TitleScreen scene
  conflicts did not materialize; develop never diverged in those scenes.

## Editor availability
- Project pinned to Unity 2022.3.47f1 (ProjectSettings/ProjectVersion.txt).
- The Unity 2022.3.47f1 editor binary could NOT be verified from this sandbox: filesystem
  access outside the working tree (searching /opt, /home, PATH) is blocked by the session
  policy, and no Unity launcher is visible from inside it. Local editor steps (scene redo,
  local AstroGame build) are therefore recorded as unverifiable here and left to the CI
  `AstroGame Build` workflow; any hand-editing that would have required the editor is
  recorded as such.
