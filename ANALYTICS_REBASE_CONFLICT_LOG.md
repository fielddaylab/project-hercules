# analytics-rebase conflict log (card 1930794554781336797)

Rebase of `analytics` (52 commits, tip c2c66477) onto `origin/develop` (tip 61f73564).
Merge base: 5c1c1ab5. The rebase flattened analytics' 8 "Merge branch 'develop' into
analytics" merge commits and replayed the remaining 46 commits.

Note on scope: the card predicted nine months of drift and scene conflicts, but develop
is only 3 commits past the merge base (918af0a8, 2f73fbfa, 61f73564 / PR #21) and those
touch only .github/workflows/build-webgl.yml, .gitmodules and Assets/WebGLTemplates/
FieldDay/* — zero file overlap with analytics. The document-refactor (PR #9) and
star-data overlay (PR #10) changes were already in the merge base and had been merged
into analytics before its tip.

## Conflicts resolved (10 files across the replay)

1. `Packages/manifest.json` (replay of aef3a26e, then silent fallout): keep develop's
   module set (no vehicles/vr/wind/xr) and the logger pin at **1.0.11** per the card —
   analytics' bump to 1.0.13 was dropped; the opengamedata entry was restored at the end
   of dependencies as "1.0.11". Wire format stays v0.1.
2. `Packages/packages-lock.json`: reverted to develop's lock (logger 1.0.11) to match.
3. `Assets/Code/UI/SubtitleDisplay.cs` (38ec1886, e180f7ce): kept develop's subtitle
   settings work (m_SubtitlesEnabled gate, SettingsUtility registration) and analytics'
   logging dispatches (DialogueAudioStart/End, SubtitleDataChanged, DialogueTextDisplayed);
   kept develop's `HandleDismissRequest(SubtitleDismissData)` signature and commented-out
   `m_CurrentWaveform`.
4. `Assets/FieldDayModules/FieldDayVox/Subtitles/SubtitleState.cs` (38ec1886, e180f7ce):
   kept develop's struct set (SubtitleDisplayData with Tag/CharacterNameOverride, new
   SubtitleDismissData); dropped analytics' stale `// public string CharacterSource;`
   comment.
5. `Assets/Code/Sky/CelestialAsset.cs` (87293ad5 + cleanup): final analytics state
   restored — ReferenceId/ConstellationId commented out as deprecated, no
   ConstellationName field, develop's OnValidate color-correction block kept.
6. `Assets/Code/Sky/AssetCreation/CelestialAssetCreator.cs` (87293ad5): final analytics
   state restored — ReadReference/ReadConstellation/ReadColor assignments stay commented
   out (matches develop's deprecated fields).
7. `Assets/Code/Sky/Focus/UIFocus.cs` (87293ad5): final analytics state restored —
   `state.ScaleOffset` used instead of the stale hardcoded `0.45f`; StarLog population
   kept.
8. `Assets/Code/Scripting/ScriptTriggers.cs` (43706773, 50eef48e): kept develop's
   `yield return ...ConstellationSnapRoutine.Replace(...)`; the intermediate
   TelescopeViewAssigned dispatch here was dropped (matches analytics' final content —
   the event is dispatched from NavigationState instead).
9. `Assets/Code/Identify/NavigationState.cs` (50eef48e, 2aac6de2): kept develop's
   `using UnityEngine.UI;` (dropped stale GraphicsBuffer-static/Linq imports), kept
   analytics' TelescopeViewLogData/TelescopeViewAssigned dispatch in OnPuzzleNavStart.
10. `Assets/_Assets/Data/Puzzles/{Andromeda,Draco,Hercules}Puzzle.asset` (43706773):
    kept develop's SolutionPairs and added analytics' `Constellation: 1/2/4` field before
    `PuzzleCoordinates:` (matches analytics' final content).

Also resolved cleanly during replay: `Assets/_Assets/Leaf/Prelude.leaf` (kept develop's
commented-out dialogue lines + analytics' `PerseidsClickable->ActivateMeteors()`),
`Assets/csc.rsp` and `Assets/us.rsp` (kept analytics' FIELD_DAY_TESTS define).

## Scene files redone by hand in the Unity editor

**NONE.** The card predicted Observatory_LogicAndScript.unity and TitleScreen_Logic.unity
would not merge textually, but develop has not modified any scene file since the merge
base, so all three analytics-touched scenes (Observatory_LogicAndScript.unity,
Prelude_Assets.unity, TitleScreen_Logic.unity) replayed through YAML cleanly and are now
byte-identical to the analytics branch's final tested state. No editor redo was needed,
and therefore no Unity 2022.3.47f1 session was required for step 4.

Verified: PreludeMeteorActivation (new analytics script) is wired via its GUID in
Prelude_Assets.unity and the script file exists; ViewNode.IsTitle / InputState fields
referenced by the scene YAML all exist. Known cosmetic leftover (pre-existing on
analytics, unchanged by this rebase): Observatory_LogicAndScript.unity serializes a
`ViewName` property that no C# class defines — Unity discards unknown serialized fields,
so it cannot break a build.

## Logger pin / wire format

- `com.fieldday.opengamedata-unity` stays at 1.0.11 (manifest + lock), satisfying
  FieldDay.Core.asmdef's `USING_OGDLOG` versionDefine (expression 1.0.6).
- Logging.cs uses OGDLog directly with no `#if USING_OGDLOG` guards — no log calls are
  silently compiled out.
- Wire format v0.1 unchanged; no event renames; gate: PASS (71 distinct events,
  SubmitGameState 15 keys).
