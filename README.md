# ![Project Hercules](https://github.com/fielddaylab/astrogame/blob/develop/Assets/_Assets/Sprites/project-hercules-mark.png)

![](https://github.com/fielddaylab/astrogame/blob/develop/Assets/_Assets/Sprites/Cutscenes/astro-splash.png)

## About

In Project Hercules, you play Astrid, an astronomer in the distant future, working to identify objects in the night sky and uncover the mystery of an impending celestial event.

Project Hercules is designed to spark excitement and curiosity about astronomy by communicating the professional practices of observational astronomers, including the use of instruments like visible telescopes, photometers, and spectrographs, as well as participation in a community of scientists. Players will learn about technologies of astronomical observation, the data they are able to collect, and the various types of celestial objects they allow us to study.

Learn more at (link soon)

## OGD Schema

Every player interaction in Project Hercules is captured as an Open Gamedata (OGD) event and uploaded to the OGD service by the game's logging code (`Assets/Code/Analytics/Logging.cs`). This section documents the complete Astro data schema: every event, the game state submitted with each event, the shared data structures, and the enums used across events.

All events share a common set of fields, supplied by the OGD client itself rather than by game code (see `OGDLogConsts` in `Assets/Code/Analytics/Logging.cs`). These common fields are repeated in every event table below, followed by that event's own parameters:

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |

### Change Log

1. Initial version (12/15/26)

### Event Categories

1. [Session & Menu](#SessionAndMenu)
2. [Progression](#Progression)
3. [Narrative & Dialog](#NarrativeAndDialog)
4. [Telescope & Observation](#TelescopeAndObservation)
5. [Stars & Identification](#StarsAndIdentification)
6. [Meteor Areas](#MeteorAreas)
7. [Reference Guide](#ReferenceGuide)
8. [Logic Puzzle](#LogicPuzzle)
9. [Decoder](#Decoder)
10. [Documents & Post-its](#DocumentsAndPostIts)
11. [Radio](#Radio)
12. [Settings](#Settings)

In addition, [Game State](#GameState), [Structures](#Structures), and [Enums](#Enums) are documented after the event categories.
<a name="SessionAndMenu"/>

### Session & Menu

1. [session_start](#session_start)
2. [game_start](#game_start)
3. [click_new_game](#click_new_game)
4. [click_resume_game](#click_resume_game)
5. [click_options_menu](#click_options_menu)
6. [click_free_play](#click_free_play)
7. [click_begin_level](#click_begin_level)
8. [pause_game](#pause_game)
9. [unpause_game](#unpause_game)
10. [switch_player_view](#switch_player_view)

<a name="session_start"/>

#### session_start

Fires once per session, when the analytics user code is assigned and the OGD session begins as the title screen starts the game.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |


<a name="game_start"/>

#### game_start

Fires when gameplay begins, after the player starts or resumes a game.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| from_resume | Boolean; whether the game was resumed from an existing save |


<a name="click_new_game"/>

#### click_new_game

Fires when the player clicks New Game on the title screen.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |


<a name="click_resume_game"/>

#### click_resume_game

Fires when the player resumes a saved game from the title screen's Continue button.

**Known defect:** the pause-menu resume handler (LogClickResumeGame) also emits click_resume_game today, so the two events are not yet distinguishable. The intended distinct name for the pause-menu event is unpause_game (fixed by C3).

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |


<a name="click_options_menu"/>

#### click_options_menu

Fires when the player opens the options menu.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |


<a name="click_free_play"/>

#### click_free_play

Fires when the player enters Free Play mode.

**Not yet emitting.** The logging handler is commented out in `Assets/Code/Analytics/Logging.cs`; C4 implements it.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |


<a name="click_begin_level"/>

#### click_begin_level

Fires when the player begins a level.

**Not yet emitting.** No handler is registered for this event in `Assets/Code/Analytics/Logging.cs` yet.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |


<a name="pause_game"/>

#### pause_game

Fires when the player pauses the game.

**Note:** LogClickPauseGame in Assets/Code/Analytics/Logging.cs currently emits this event as click_pause_game; the canonical name is pause_game.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |


<a name="unpause_game"/>

#### unpause_game

Fires when the player resumes the game from the pause menu.

**Known defect:** currently emitted as click_resume_game by LogClickResumeGame, colliding with the title-screen Continue event. C3 renames it to unpause_game.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |


<a name="switch_player_view"/>

#### switch_player_view

Fires when the player switches to a different camera view.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| view_id | Name of the view node the player switched to (upper-case) |


<a name="Progression"/>

### Progression

1. [level_start](#level_start)
2. [level_complete](#level_complete)
3. [access_level_unlocked](#access_level_unlocked)
4. [tool_unlocked](#tool_unlocked)
5. [wavelength_filter_unlocked](#wavelength_filter_unlocked)

<a name="level_start"/>

#### level_start

Fires when a level begins.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| level_number | Integer; the level that started |


<a name="level_complete"/>

#### level_complete

Fires when a level is completed.

**Note:** LogLevelEnd in Assets/Code/Analytics/Logging.cs currently emits this event as level_end; the canonical name is level_complete.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| level_number | Integer; the level that was completed |


<a name="access_level_unlocked"/>

#### access_level_unlocked

Fires when access to a new level is unlocked.

**Not yet emitting.** No handler is registered for this event in `Assets/Code/Analytics/Logging.cs` yet.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |


<a name="tool_unlocked"/>

#### tool_unlocked

Fires when the player unlocks a new instrument or tool.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| tool_name | Name of the unlocked tool |


<a name="wavelength_filter_unlocked"/>

#### wavelength_filter_unlocked

Fires when the player unlocks a new wavelength filter.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| wavelength_type | The unlocked filter: VISIBLE, BLUE, or INFRARED |


<a name="NarrativeAndDialog"/>

### Narrative & Dialog

1. [cutscene_start](#cutscene_start)
2. [cutscene_end](#cutscene_end)
3. [dialog_audio_start](#dialog_audio_start)
4. [dialog_audio_end](#dialog_audio_end)
5. [dialog_text_displayed](#dialog_text_displayed)
6. [click_skip_dialog_line](#click_skip_dialog_line)
7. [hint_displayed](#hint_displayed)
8. [hint_hidden](#hint_hidden)

<a name="cutscene_start"/>

#### cutscene_start

Fires when a cutscene begins.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| cutscene_id | Identifier of the cutscene that started |


<a name="cutscene_end"/>

#### cutscene_end

Fires when a cutscene ends.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| cutscene_id | Identifier of the cutscene that ended |


<a name="dialog_audio_start"/>

#### dialog_audio_start

Fires when a line of voiced dialogue begins playing.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| line_id | Identifier of the dialogue line |
| script_content | The text of the dialogue line |
| speaker_id | Identifier of the character speaking |


<a name="dialog_audio_end"/>

#### dialog_audio_end

Fires when a line of voiced dialogue finishes playing.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| line_id | Identifier of the dialogue line |
| speaker_id | Identifier of the character who spoke |


<a name="dialog_text_displayed"/>

#### dialog_text_displayed

Fires when a line of dialogue text is displayed.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| line_id | Identifier of the dialogue line |
| script_content | The text of the dialogue line |
| speaker_id | Identifier of the character speaking |


<a name="click_skip_dialog_line"/>

#### click_skip_dialog_line

Fires when the player skips a line of dialogue.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| line_id | Identifier of the skipped dialogue line |
| speaker_id | Identifier of the character who spoke |


<a name="hint_displayed"/>

#### hint_displayed

Fires when a hint is shown to the player.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| hint_id | Identifier of the displayed hint |
| text_content | The text of the hint |


<a name="hint_hidden"/>

#### hint_hidden

Fires when a displayed hint is hidden.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| hint_id | Identifier of the hidden hint |


<a name="TelescopeAndObservation"/>

### Telescope & Observation

1. [turn_telescope](#turn_telescope)
2. [telescope_view_assigned](#telescope_view_assigned)
3. [telescope_stencil_displayed](#telescope_stencil_displayed)
4. [found_telescope_view](#found_telescope_view)
5. [locator_closer](#locator_closer)
6. [locator_further](#locator_further)
7. [select_wavelength_mode](#select_wavelength_mode)
8. [toggle_magnitude_mode](#toggle_magnitude_mode)

<a name="turn_telescope"/>

#### turn_telescope

Fires when the player releases the telescope controls after turning the telescope.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| direction | Direction the telescope was turned |
| new_orientation | The telescope's rotation quaternion at release, as an object with x, y, z, and w floats |


<a name="telescope_view_assigned"/>

#### telescope_view_assigned

Fires when the game assigns the telescope a goal orientation for a constellation view.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| constellation_id | The assigned constellation |
| goal_orientation | The goal orientation, stringified as a vector |


<a name="telescope_stencil_displayed"/>

#### telescope_stencil_displayed

Fires when the constellation stencil overlay is displayed over the telescope view.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| constellation_id | The constellation shown in the stencil |
| constellation | List of star_id values for the constellation's stars |
| connected_stars | List of connected star pairs shown by the stencil, each an object with edgeA and edgeB star_id values |


<a name="found_telescope_view"/>

#### found_telescope_view

Fires when the player finds the telescope view for an assigned constellation.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| constellation_id | The constellation found |
| constellation | List of star_id values for the constellation's stars |


<a name="locator_closer"/>

#### locator_closer

Fires when the locator reading moves closer to its target.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| new_proximity | Integer; the new locator proximity level |


<a name="locator_further"/>

#### locator_further

Fires when the locator reading moves further from its target.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| new_proximity | Integer; the new locator proximity level |


<a name="select_wavelength_mode"/>

#### select_wavelength_mode

Fires when the player selects a different wavelength viewing mode.

**Not yet emitting.** No handler is registered for this event in `Assets/Code/Analytics/Logging.cs` yet. Switching the monitor filter currently only updates the game state field wavelength_setting without raising an event.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |


<a name="toggle_magnitude_mode"/>

#### toggle_magnitude_mode

Fires when the player toggles the magnitude display between apparent and absolute.

**Known defect:** Assets/Code/Analytics/Logging.cs line 1410 currently emits RELATIVE instead of APPARENT when absolute magnitude is off; C2 fixes this. ABSOLUTE/APPARENT is correct, matching the game's own ApparentMagnitude/AbsoluteMagnitude convention.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| new_mode | The new magnitude mode: ABSOLUTE or APPARENT |


<a name="StarsAndIdentification"/>

### Stars & Identification

1. [star_assigned](#star_assigned)
2. [star_highlighted](#star_highlighted)
3. [star_unhighlighted](#star_unhighlighted)
4. [hover_star](#hover_star)
5. [click_select_star](#click_select_star)
6. [constellation_identification_assigned](#constellation_identification_assigned)
7. [select_classification](#select_classification)
8. [toggle_spectral_element](#toggle_spectral_element)
9. [click_submit_star_identification](#click_submit_star_identification)
10. [star_identification_accepted](#star_identification_accepted)
11. [star_identification_rejected](#star_identification_rejected)
12. [points_needed_displayed](#points_needed_displayed)

<a name="star_assigned"/>

#### star_assigned

Fires when the game assigns a star to the player.

**Not yet emitting.** The logging handler is commented out in `Assets/Code/Analytics/Logging.cs`; C4 implements it.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| star_id | The assigned star |


<a name="star_highlighted"/>

#### star_highlighted

Fires when a star becomes highlighted.

**Not yet emitting.** The logging handler is commented out in `Assets/Code/Analytics/Logging.cs`; C4 implements it.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| star_id | The highlighted star |


<a name="star_unhighlighted"/>

#### star_unhighlighted

Fires when a star stops being highlighted.

**Not yet emitting.** The logging handler is commented out in `Assets/Code/Analytics/Logging.cs`; C4 implements it.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| star_id | The unhighlighted star |


<a name="hover_star"/>

#### hover_star

Fires when the player hovers the cursor over a star.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| star_id | The hovered star |


<a name="click_select_star"/>

#### click_select_star

Fires when the player clicks to select a star.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| star_data | The full record of the selected star; see the Star structure below |
| known_data | List of classifications the player already knows about this star, each an object with identification_type and category |


<a name="constellation_identification_assigned"/>

#### constellation_identification_assigned

Fires when the game assigns a constellation identification task.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| constellation_id | The assigned constellation |
| constellation | List of star_id values for the constellation's stars |
| points_needed | The number of points required to complete the identification (stringified integer) |
| identification_type | The identification type accepted for this task |


<a name="select_classification"/>

#### select_classification

Fires when the player selects a classification option.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| category | The identification category selected |
| classification | The specific classification chosen |


<a name="toggle_spectral_element"/>

#### toggle_spectral_element

Fires when the player toggles a spectral element on or off in the spectrograph.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| toggle | ON or OFF |
| new_spectral_selection | List of element symbols selected after the toggle |


<a name="click_submit_star_identification"/>

#### click_submit_star_identification

Fires when the player submits a star identification.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| star_id | The submitted star |
| category | The identification category submitted |
| classification | The submitted classification: a label, or a list of element symbols for spectral submissions |


<a name="star_identification_accepted"/>

#### star_identification_accepted

Fires when a submitted star identification is accepted.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| star_id | The accepted star |
| category | The identification category accepted |
| earned_point | Boolean; whether the submission earned a point |


<a name="star_identification_rejected"/>

#### star_identification_rejected

Fires when a submitted star identification is rejected.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| star_id | The rejected star |
| category | The identification category submitted |
| classification | The classification the player submitted |
| correct_classification | The correct classification of the star |


<a name="points_needed_displayed"/>

#### points_needed_displayed

Fires when the points required for a star identification are updated and displayed.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| points_needed | Integer; the total points required |
| points_earned | Integer; the points earned so far |


<a name="MeteorAreas"/>

### Meteor Areas

1. [meteor_area_assigned](#meteor_area_assigned)
2. [meteor_area_highlighted](#meteor_area_highlighted)
3. [meteor_area_unhighlighted](#meteor_area_unhighlighted)

<a name="meteor_area_assigned"/>

#### meteor_area_assigned

Fires when a meteor area is assigned to the player.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |


<a name="meteor_area_highlighted"/>

#### meteor_area_highlighted

Fires when a meteor area becomes highlighted.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |


<a name="meteor_area_unhighlighted"/>

#### meteor_area_unhighlighted

Fires when a meteor area stops being highlighted.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |


<a name="ReferenceGuide"/>

### Reference Guide

1. [click_open_reference_guide](#click_open_reference_guide)
2. [click_dismiss_reference_guide](#click_dismiss_reference_guide)
3. [zoom_reference_guide](#zoom_reference_guide)
4. [unzoom_reference_guide](#unzoom_reference_guide)
5. [select_reference_guide_tab](#select_reference_guide_tab)
6. [turn_reference_page](#turn_reference_page)

<a name="click_open_reference_guide"/>

#### click_open_reference_guide

Fires when the player opens the reference guide.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| page_id | The reference guide page that was opened |


<a name="click_dismiss_reference_guide"/>

#### click_dismiss_reference_guide

Fires when the player closes the reference guide.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| page_id | The reference guide page that was closed |


<a name="zoom_reference_guide"/>

#### zoom_reference_guide

Fires when the player zooms in on the reference guide.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| page_id | The page being zoomed |


<a name="unzoom_reference_guide"/>

#### unzoom_reference_guide

Fires when the player zooms out of the reference guide.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| page_id | The page being unzoomed |


<a name="select_reference_guide_tab"/>

#### select_reference_guide_tab

Fires when the player selects a different reference guide tab.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| tab_name | The selected tab |
| new_page_id | The page shown after the tab change |


<a name="turn_reference_page"/>

#### turn_reference_page

Fires when the player turns a page in the reference guide.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| direction | LEFT or RIGHT |
| new_page_id | The page shown after the turn |


<a name="LogicPuzzle"/>

### Logic Puzzle

1. [logic_puzzle_start](#logic_puzzle_start)
2. [logic_puzzle_complete](#logic_puzzle_complete)
3. [select_puzzle_cell](#select_puzzle_cell)
4. [click_tool_load](#click_tool_load)
5. [transfer_value_to_cell](#transfer_value_to_cell)
6. [click_submit_puzzle](#click_submit_puzzle)
7. [logic_puzzle_accepted](#logic_puzzle_accepted)
8. [logic_puzzle_rejected](#logic_puzzle_rejected)

<a name="logic_puzzle_start"/>

#### logic_puzzle_start

Fires when a logic puzzle begins.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| puzzle_info | List of the puzzle's clues |
| puzzle_id | Identifier of the puzzle |
| puzzle_contents | List of the puzzle's pre-filled rows; see the PuzzleRow structure below |
| puzzle_properties | List of data properties the player must fill in for the puzzle |


<a name="logic_puzzle_complete"/>

#### logic_puzzle_complete

Fires when a logic puzzle is completed.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| puzzle_id | Identifier of the completed puzzle |


<a name="select_puzzle_cell"/>

#### select_puzzle_cell

Fires when the player selects a cell in the logic puzzle.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| tool_name | The instrument in use |
| star_id | The star currently in the selected cell slot |
| value | The value held by the selected cell (optional) |


<a name="click_tool_load"/>

#### click_tool_load

Fires when the player loads a value from an instrument into the puzzle.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| tool_name | The instrument used |
| star_id | The currently selected star |
| value | The value loaded from the instrument |


<a name="transfer_value_to_cell"/>

#### transfer_value_to_cell

Fires when the player transfers a value into a puzzle cell.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| tool_name | The instrument used |
| star_id | The star in the target cell slot |
| value | The transferred value |
| source_star | The star the value was transferred from |


<a name="click_submit_puzzle"/>

#### click_submit_puzzle

Fires when the player submits the logic puzzle.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| puzzle_id | Identifier of the submitted puzzle |
| puzzle_contents | List of the puzzle's rows at submission; see the PuzzleRow structure below |


<a name="logic_puzzle_accepted"/>

#### logic_puzzle_accepted

Fires when a submitted logic puzzle is accepted.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| puzzle_id | Identifier of the accepted puzzle |


<a name="logic_puzzle_rejected"/>

#### logic_puzzle_rejected

Fires when a submitted logic puzzle is rejected.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| puzzle_id | Identifier of the rejected puzzle |
| incorrect_stars | List of star_id values for the stars placed incorrectly |
| new_puzzle_contents | List of the puzzle's rows after the rejected submission |


<a name="Decoder"/>

### Decoder

1. [set_decoder_letter](#set_decoder_letter)
2. [submit_decoder_guess](#submit_decoder_guess)
3. [decoder_guess_accepted](#decoder_guess_accepted)
4. [decoder_guess_rejected](#decoder_guess_rejected)

Handlers for these events are defined in `Assets/Code/Analytics/Logging.cs` but are not yet registered in RegisterEvents (wiring pending).

<a name="set_decoder_letter"/>

#### set_decoder_letter

Fires when the player sets a letter in the decoder.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| index | Integer (0 to 4); the decoder slot that was set |
| letter | The letter placed in the slot |
| new_sequence | The full decoder sequence after the change |


<a name="submit_decoder_guess"/>

#### submit_decoder_guess

Fires when the player submits a decoder guess.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| sequence | The guessed sequence |


<a name="decoder_guess_accepted"/>

#### decoder_guess_accepted

Fires when a decoder guess is accepted.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |


<a name="decoder_guess_rejected"/>

#### decoder_guess_rejected

Fires when a decoder guess is rejected.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |


<a name="DocumentsAndPostIts"/>

### Documents & Post-its

1. [new_document_received](#new_document_received)
2. [click_view_document](#click_view_document)
3. [click_document_flip](#click_document_flip)
4. [click_dismiss_document](#click_dismiss_document)
5. [postit_received](#postit_received)
6. [click_dismiss_postit](#click_dismiss_postit)
7. [grab_post_it](#grab_post_it)
8. [place_post_it](#place_post_it)
9. [post_it_match_accepted](#post_it_match_accepted)
10. [post_it_match_rejected](#post_it_match_rejected)

<a name="new_document_received"/>

#### new_document_received

Fires when the player receives a new document.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| document_id | Identifier (title) of the received document |
| text_content | The document's text content (planned; currently commented out in Assets/Code/Analytics/Logging.cs) |


<a name="click_view_document"/>

#### click_view_document

Fires when the player views a document.

**Known defect:** LogClickViewDocument in Assets/Code/Analytics/Logging.cs currently emits new_document_received instead of click_view_document, so viewing a document is indistinguishable from receiving one. C3 fixes this; the intended behaviour is a distinct click_view_document event for viewing an already-received document.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| document_id | Identifier (title) of the viewed document |
| text_content | The document's text content (planned; currently commented out in Assets/Code/Analytics/Logging.cs) |


<a name="click_document_flip"/>

#### click_document_flip

Fires when the player flips a document over.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| document_id | Identifier (title) of the flipped document |
| to_side | FRONT or BACK; the side flipped to |
| text_content | The text content of the side shown (planned; currently commented out in Assets/Code/Analytics/Logging.cs) |


<a name="click_dismiss_document"/>

#### click_dismiss_document

Fires when the player dismisses a document.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |


<a name="postit_received"/>

#### postit_received

Fires when the player receives a new post-it.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| postit_id | Identifier of the received post-it |
| text_content | The post-it's text content (planned; currently commented out in Assets/Code/Analytics/Logging.cs) |


<a name="click_dismiss_postit"/>

#### click_dismiss_postit

Fires when the player dismisses a post-it.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| postit_id | Identifier of the dismissed post-it |


<a name="grab_post_it"/>

#### grab_post_it

Fires when the player picks up a post-it.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| postit_id | Identifier of the picked-up post-it |


<a name="place_post_it"/>

#### place_post_it

Fires when the player places a held post-it down.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| postit_id | Identifier of the placed post-it |
| target_id | Where the post-it was placed: a document identifier, or BOARD |
| correct_target | The document the post-it belongs to |


<a name="post_it_match_accepted"/>

#### post_it_match_accepted

Fires when a placed post-it matches its target.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| postit_id | Identifier of the matched post-it |


<a name="post_it_match_rejected"/>

#### post_it_match_rejected

Fires when a placed post-it does not match its target.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| postit_id | Identifier of the misplaced post-it |
| target_id | Where the post-it was placed: a document identifier, or BOARD |
| correct_target | The document the post-it belongs to |


<a name="Radio"/>

### Radio

1. [start_radio_adjust](#start_radio_adjust)
2. [end_radio_adjust](#end_radio_adjust)
3. [radio_secret_found](#radio_secret_found)

<a name="start_radio_adjust"/>

#### start_radio_adjust

Fires when the player begins adjusting the radio.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| radio_frequency | The radio frequency when tuning started |


<a name="end_radio_adjust"/>

#### end_radio_adjust

Fires when the player stops adjusting the radio.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| radio_frequency | The final radio frequency |


<a name="radio_secret_found"/>

#### radio_secret_found

Fires when the player tunes the radio to a secret frequency.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| message_id | Identifier of the secret message found |
| radio_frequency | The frequency the secret was found at |


<a name="Settings"/>

### Settings

1. [set_volume](#set_volume)
2. [toggle_fullscreen](#toggle_fullscreen)
3. [toggle_camera_drift](#toggle_camera_drift)

Handlers for these events are defined in `Assets/Code/Analytics/Logging.cs` but are not yet registered in RegisterEvents (wiring pending).

<a name="set_volume"/>

#### set_volume

Fires when the player changes a volume setting.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| audio_bus | MASTER, VOICE, MUSIC, or SFX |
| new_volume | The new volume level (float) |


<a name="toggle_fullscreen"/>

#### toggle_fullscreen

Fires when the player toggles fullscreen mode.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| toggled | ON or OFF |


<a name="toggle_camera_drift"/>

#### toggle_camera_drift

Fires when the player toggles camera drift.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of the current event, assigned by the OGD core |
| user_id | The player's user code, assigned when the session starts |
| app_id | The game's application identifier |
| app_version | The game's application version |
| app_branch | The build branch the game was built from |
| client_log_version | The client log schema version (currently `1`) |
| toggled | ON or OFF |


## Game State

<a name="GameState"/>

Every event uploaded to the OGD service is accompanied by the player's current game state, so that analysts always have the context in which an event occurred. The state is built in `SubmitGameState` in `Assets/Code/Analytics/Logging.cs`. The table below documents the canonical game state fields; where the client currently emits a different field name, that is noted.

| Parameter | Description |
| --- | --- |
| current_level | Integer; the level the player is currently on |
| unlocked_tools | List of strings; names of the instruments and tools the player has unlocked |
| unlocked_wavelengths | List of strings; the wavelength filters the player has unlocked (currently emitted as `unlocked_filters`) |
| telescope_orientation | Array of four floats `[w, x, y, z]`; the telescope's rotation quaternion |
| locator_proximity_level | Integer; the current locator proximity level (currently emitted as `locator_proximity`) |
| wavelength_setting | String; the wavelength filter currently selected on the monitor: `VISIBLE`, `BLUE`, or `INFRARED` (currently emitted as `wavelength_filter`) |
| magnitude_setting | String; the current magnitude display mode, `ABSOLUTE` or `APPARENT` (currently emitted as `magnitude_mode`) |
| id_points_needed | Integer; the points required to complete the current star identification (currently emitted as `points_needed`) |
| id_points_earned | Integer; the points earned so far on the current star identification (currently emitted as `points_earned`) |
| selected_star | Object; the star the player currently has selected, or null; see the [Star](#Star) structure below |
| logic_puzzle | Object; the logic puzzle currently in progress, with its clues, id, contents, and required properties |
| seconds_from_launch | Integer; the number of seconds since the game launched. **Not yet emitted** by the client |
| documents | Object; the state of the player's received documents and post-its. **Not yet emitted** by the client |

<a name="Structures"/>

## Structures

Some event and game state parameters are composite objects. The two shared structures are documented here.

<a name="Star"/>

#### Star

The full record of a star, submitted as `star_data` in `click_select_star` and as `selected_star` in the game state.

| Parameter | Description |
| --- | --- |
| star_id | The star's display name |
| coordinates | Object; the star's equatorial coordinates: `right_ascension` (`hours`, `minutes`, `seconds`) and `declination` (`degrees`, `minutes`, `seconds`) |
| distance | Number; the star's distance |
| color | Number; the star's color index |
| temperature | Integer; the star's surface temperature |
| visible_magnitude | Number; the star's apparent magnitude in visible light |
| blue_magnitude | Number; the star's apparent magnitude in blue light |
| infrared_magnitude | Number; the star's apparent magnitude in infrared light |
| absolute_magnitude | Number; the star's absolute magnitude |
| spectral_elements | String; the symbols of the star's spectral elements |
| is_highlighted | Boolean; whether the star is currently highlighted |

<a name="PuzzleRow"/>

#### PuzzleRow

A row of a logic puzzle's pre-filled contents, submitted in `puzzle_contents` for `logic_puzzle_start`, `click_submit_puzzle`, and `logic_puzzle_rejected`, and in the game state's `logic_puzzle`.

| Parameter | Description |
| --- | --- |
| name | String; the star's display name (present only when the row provides its name) |
| coords | String; the star's right ascension and declination (present only when the row provides its coordinates) |

## Enums

<a name="Enums"/>

The following enums define the allowed values for enum-typed parameters across events and the game state. Where the client's current code differs from the canonical values, that is noted.

#### StarID

The display name of a celestial object (`star_id` parameters). An open set: any star or celestial asset name in the game.

#### Wavelengths

`VISIBLE`, `BLUE`, `INFRARED`. Used by `wavelength_type` (wavelength_filter_unlocked) and the `wavelength_setting` game state field.

#### Elements

The spectral elements the spectrograph can detect: Hydrogen, Helium, Carbon, Iron, Calcium, Sodium, Magnesium, Oxygen, Titanium, and Lithium. Used by `spectral_elements` (Star structure) and `new_spectral_selection` (toggle_spectral_element).

#### Categories

The star identification categories: `BRIGHTNESS`, `SPECTRAL_TYPE`, `ELEMENTS`, `HISTORICAL`, `SPECTRAL_TYPE_DWARF`, `LUMINOSITY`. Used by the `category` parameter of the star identification events and `select_classification`.

#### MagnitudeSettings

`ABSOLUTE`, `APPARENT`. Used by `magnitude_setting` in the game state and `new_mode` in toggle_magnitude_mode. These are the correct values, matching the game's own `ApparentMagnitude`/`AbsoluteMagnitude` convention. **Known defect:** the code's `MagnitudeMode` enum also defines `RELATIVE`, and `Assets/Code/Analytics/Logging.cs` line 1410 currently emits `RELATIVE` instead of `APPARENT`; C2 fixes this.

#### DocumentIDs

The identifiers of the game's documents (`document_id` parameters). An open set: document asset titles.

#### PostItIDs

The identifiers of the game's post-its (`postit_id` parameters). An open set: post-it asset identifiers.

#### Instruments

The player's instruments: `PHOTOMETER`, `COLOR_METER`, `TEMPERATURE_METER`, `SPECTROMETER`, `PARALLAX`, `DECODER`, `COORDINATES`, `NONE`. Used by the `tool_name` parameter of the logic puzzle events.

#### DataProperties

The data types a puzzle can require the player to fill in: `NAME`, `COORDINATES`, `COLOR`, `APPARENT_MAGNITUDE`, `ABSOLUTE_MAGNITUDE`, `MATERIAL_SPECTRUM`, `TEMPERATURE`, `DISTANCE`, `HISTORICAL_COORDINATES`, `HISTORICAL_APPARENT_MAGNITUDE`, `BLUE_MAGNITUDE`, `INFRARED_MAGNITUDE`, `HISTORICAL_COLOR`, `COLOR_INDEX`. Used by `puzzle_properties`.

#### Constellations

The game's constellations: `URSA_MAJOR`, `ANDROMEDA`, `DRACO`, `ERIDANUS`, `HERCULES`, `HYDRA`, `LEO`, `ORION`, `PERSEUS`, `TAURUS`. Used by `constellation_id`.

#### AudioBuses

`MASTER`, `VOICE`, `MUSIC`, `SFX`. Used by `audio_bus` in set_volume.

#### IdentificationTypes

The identification type labels shown to the player: `BRIGHTNESS`, `SPECTRAL-TYPE`, `LUMINOSITY`. Used by `identification_type` (constellation_identification_assigned) and `known_data.identification_type` (click_select_star).

#### ViewIDs

The names of the game's camera view nodes, upper-case (`view_id` in switch_player_view). An open set: the view node names in the game.

