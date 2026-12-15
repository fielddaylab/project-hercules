# ![Project Hercules](https://github.com/fielddaylab/astrogame/blob/develop/Assets/_Assets/Sprites/project-hercules-mark.png)

![](https://github.com/fielddaylab/astrogame/blob/develop/Assets/_Assets/Sprites/Cutscenes/astro-splash.png)

## About

In Project Hercules, you play Astrid, an astronomer in the distant future, working to identify objects in the night sky and uncover the mystery of an impending celestial event.

Project Hercules is designed to spark excitement and curiosity about astronomy by communicating the professional practices of observational astronomers, including the use of instruments like visible telescopes, photometers, and spectrographs, as well as participation in a community of scientists. Players will learn about technologies of astronomical observation, the data they are able to collect, and the various types of celestial objects they allow us to study.

Learn more at (link soon)

## OGD Schema

Project Hercules logs player gameplay through the Open Game Data (OGD) logging pipeline. The `Logging` component (`Assets/Code/Analytics/Logging.cs`) hooks the game's event system into `OGDLog`, which writes each event as a JSON record, attaches a shared `game_state` snapshot, and uploads batches to the OGD logger endpoint (mirrored to Firebase when configured).

Every event record carries a fixed set of common fields in its body: `event_name` (the event name documented in each entry below), `event_sequence_index`, `client_time`, and `client_offset`. The surrounding upload carries the session and application context — `user_id`, `session_id`, `app_id`, `app_version`, `app_branch`, and `log_version` — which the logger joins onto every event. Each event's parameter table below lists these shared fields first, followed by the event-specific parameters.

### Change Log

1. Initial version (12/15/26)

### Event Categories

1. [Session & Menu](#SessionMenu)
2. [Progression](#Progression)
3. [Narrative & Dialog](#NarrativeDialog)
4. [Telescope & Observation](#TelescopeObservation)
5. [Stars & Identification](#StarsIdentification)
6. [Meteor Areas](#MeteorAreas)
7. [Reference Guide](#ReferenceGuide)
8. [Logic Puzzle](#LogicPuzzle)
9. [Decoder](#Decoder)
10. [Documents & Post-its](#DocumentsPostIts)
11. [Radio](#Radio)
12. [Settings](#Settings)

<a name="SessionMenu"/>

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

Fires once per session when the player user code is assigned and logging is initialized.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |

<a name="game_start"/>

#### game_start

Fires when gameplay begins, either from a new game or from a resumed session.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| from_resume | Whether gameplay began by resuming a saved session (`true`) or starting fresh (`false`) |

<a name="click_new_game"/>

#### click_new_game

Fires when the player clicks **New Game** on the title screen.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |

<a name="click_resume_game"/>

#### click_resume_game

Fires when the player resumes gameplay.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |

> **Known defect (fixed by C3):** this name is currently emitted by two different methods — `LogClickContinueGame` (title-screen *Continue*) and `LogClickResumeGame` (un-pausing from the pause menu) — so the two actions are indistinguishable in the data. C3 splits them into distinct event names.

<a name="click_options_menu"/>

#### click_options_menu

Fires when the player opens the options menu.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |

<a name="click_free_play"/>

#### click_free_play

Fires when the player enters free-play mode from the title screen.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |

> **Not yet emitting.** The logging method exists in `Logging.cs` but is commented out, and its body currently carries the wrong event name (`click_options_menu`). Implemented by C4.

<a name="click_begin_level"/>

#### click_begin_level

Fires when the player begins a level from the level-select flow.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |

> **Not yet emitting.** No emitter exists in `Logging.cs` yet. Implemented by C4.

<a name="pause_game"/>

#### pause_game

Fires when the player pauses gameplay.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |

> **Not yet emitting under this name.** The pause button currently emits the non-canonical name `click_pause_game`. C3 renames/splits these events.

<a name="unpause_game"/>

#### unpause_game

Fires when the player resumes gameplay from the pause menu.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |

> **Not yet emitting under this name.** Un-pausing currently emits `click_resume_game` (see the collision note above). C3 renames/splits these events.

<a name="switch_player_view"/>

#### switch_player_view

Fires when the player switches to a different camera view or location node.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| view_id | Name of the destination view node, upper-cased |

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
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| level_number | The level number that started |

<a name="level_complete"/>

#### level_complete

Fires when the player completes a level.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| level_number | The level number that was completed |

> **Not yet emitting under this name.** Level completion currently emits the non-canonical name `level_end` (with the same `level_number` parameter). Renamed by C3/C4.

<a name="access_level_unlocked"/>

#### access_level_unlocked

Fires when the player gains access to a new level or area of the game.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |

> **Not yet emitting.** No emitter exists in `Logging.cs` yet. Implemented by C4.

<a name="tool_unlocked"/>

#### tool_unlocked

Fires when an observation instrument becomes available to the player.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| tool_name | Name of the unlocked instrument (an `Instruments` value) |

<a name="wavelength_filter_unlocked"/>

#### wavelength_filter_unlocked

Fires when a wavelength filter becomes available to the player.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| wavelength_type | The unlocked filter (`Wavelengths` value: `VISIBLE`, `BLUE`, or `INFRARED`) |


<a name="NarrativeDialog"/>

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
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| cutscene_id | Identifier of the cutscene that started |

<a name="cutscene_end"/>

#### cutscene_end

Fires when a cutscene ends.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| cutscene_id | Identifier of the cutscene that ended |

<a name="dialog_audio_start"/>

#### dialog_audio_start

Fires when the audio playback of a dialogue line begins.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| line_id | Identifier of the dialogue line |
| script_content | The spoken text of the line |
| speaker_id | Source identifier of the speaking character |

<a name="dialog_audio_end"/>

#### dialog_audio_end

Fires when the audio playback of a dialogue line finishes.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| line_id | Identifier of the dialogue line |
| speaker_id | Source identifier of the speaking character |

<a name="dialog_text_displayed"/>

#### dialog_text_displayed

Fires when the subtitle text of a dialogue line is displayed.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| line_id | Identifier of the dialogue line |
| script_content | The displayed text of the line |
| speaker_id | Source identifier of the speaking character |

<a name="click_skip_dialog_line"/>

#### click_skip_dialog_line

Fires when the player skips the current dialogue line.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| line_id | Identifier of the skipped dialogue line |
| speaker_id | Source identifier of the speaking character |

<a name="hint_displayed"/>

#### hint_displayed

Fires when a hint is shown to the player.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| hint_id | Identifier of the displayed hint |
| text_content | The hint text shown |

<a name="hint_hidden"/>

#### hint_hidden

Fires when a displayed hint is hidden from the player.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| hint_id | Identifier of the hidden hint |


<a name="TelescopeObservation"/>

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

Fires when the player turns the telescope.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| direction | Direction the telescope was turned |
| new_orientation | The telescope's orientation quaternion at the moment of the event, as an object with `x`, `y`, `z`, `w` fields |

<a name="telescope_view_assigned"/>

#### telescope_view_assigned

Fires when the game assigns a target telescope view (a constellation to find).

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| constellation_id | The target constellation (`Constellations` value) |
| goal_orientation | The orientation the telescope must reach, as a stringified `Vector3` |

<a name="telescope_stencil_displayed"/>

#### telescope_stencil_displayed

Fires when the constellation stencil overlay is displayed in the telescope view.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| constellation_id | The constellation shown by the stencil (`Constellations` value) |
| constellation | List of objects, each with a `star_id` field: the stars of the constellation |
| connected_stars | List of objects, each with a `pair` field holding `edgeA` and `edgeB` star IDs: the lines drawn between constellation stars |

<a name="found_telescope_view"/>

#### found_telescope_view

Fires when the player successfully aligns the telescope with a constellation view.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| constellation_id | The constellation found (`Constellations` value) |
| constellation | List of objects, each with a `star_id` field: the stars of the found constellation |

<a name="locator_closer"/>

#### locator_closer

Fires when the locator moves the player closer to the target view.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| new_proximity | The new proximity level after moving closer |

<a name="locator_further"/>

#### locator_further

Fires when the locator moves the player further from the target view.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| new_proximity | The new proximity level after moving further |

<a name="select_wavelength_mode"/>

#### select_wavelength_mode

Fires when the player switches the observation wavelength filter.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |

> **Not yet emitting.** Filter switches update the `wavelength_setting` game-state field but no event is logged yet. Implemented by C4.

<a name="toggle_magnitude_mode"/>

#### toggle_magnitude_mode

Fires when the player toggles between absolute and apparent magnitude display.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| new_mode | The new magnitude mode: `ABSOLUTE` or `APPARENT` |

> **Known defect (fixed by C2):** the correct values are `ABSOLUTE` and `APPARENT`, matching the game's own `ApparentMagnitude`/`AbsoluteMagnitude` convention (David + Luke, 2026-12-15), but `Logging.cs` line 1410 currently emits `RELATIVE` instead of `APPARENT`.


<a name="StarsIdentification"/>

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

Fires when a specific star is designated as the current identification target.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| star_id | Identifier of the assigned star (`StarIDs` value) |

> **Not yet emitting.** The logging method exists in `Logging.cs` but is commented out, along with its event registration. Implemented by C4.

<a name="star_highlighted"/>

#### star_highlighted

Fires when a star becomes highlighted on the monitor.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| star_id | Identifier of the highlighted star (`StarIDs` value) |

> **Not yet emitting.** The logging method exists in `Logging.cs` but is commented out, along with its event registration. Implemented by C4.

<a name="star_unhighlighted"/>

#### star_unhighlighted

Fires when a highlighted star loses its highlight on the monitor.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| star_id | Identifier of the unhighlighted star (`StarIDs` value) |

> **Not yet emitting.** The logging method exists in `Logging.cs` but is commented out, along with its event registration. Implemented by C4.

<a name="hover_star"/>

#### hover_star

Fires when the player hovers the cursor over a star on the monitor.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| star_id | Identifier of the hovered star (`StarIDs` value) |

<a name="click_select_star"/>

#### click_select_star

Fires when the player clicks a star on the monitor to select it.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| star_data | The selected star as a [Star](#star) structure |
| known_data | List of objects, each with a `star_known_datum` field holding `identification_type` and `category`: classifications of this star the player has already established |

<a name="constellation_identification_assigned"/>

#### constellation_identification_assigned

Fires when the game assigns a star-identification challenge for a constellation view.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| constellation_id | The constellation being identified (`Constellations` value) |
| constellation | List of objects, each with a `star_id` field: the stars of the constellation |
| points_needed | Number of identification points needed to complete the challenge |
| identification_type | The accepted identification method (`Categories` value) |

<a name="select_classification"/>

#### select_classification

Fires when the player selects a classification for a star.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| category | The identification category selected (`Categories` value) |
| classification | The selected classification label (or element symbols for spectral selections) |

<a name="toggle_spectral_element"/>

#### toggle_spectral_element

Fires when the player toggles a spectral element on or off in the spectrograph selection.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| toggle | `ON` or `OFF` |
| new_spectral_selection | The updated selection: a list of objects with a `Material` field (see `Elements`) |

<a name="click_submit_star_identification"/>

#### click_submit_star_identification

Fires when the player submits a star identification for review.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| star_id | The submitted star's display name |
| category | The identification category submitted (`Categories` value) |
| classification | The submitted classification: a label string, or an element list for spectral submissions |

<a name="star_identification_accepted"/>

#### star_identification_accepted

Fires when a submitted star identification is accepted.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| star_id | The accepted star's display name |
| category | The accepted identification category (`Categories` value) |
| earned_point | Whether the submission earned an identification point |

<a name="star_identification_rejected"/>

#### star_identification_rejected

Fires when a submitted star identification is rejected (duplicate, incorrect, or invalid).

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| star_id | The rejected star's display name |
| category | The rejected identification category (`Categories` value) |
| classification | The rejected classification as submitted |
| correct_classification | The correct classification for that category |

<a name="points_needed_displayed"/>

#### points_needed_displayed

Fires when the identification-points indicator is displayed after a points update.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| points_needed | Total identification points needed |
| points_earned | Identification points the player has earned so far |


<a name="MeteorAreas"/>

### Meteor Areas

1. [meteor_area_assigned](#meteor_area_assigned)
2. [meteor_area_highlighted](#meteor_area_highlighted)
3. [meteor_area_unhighlighted](#meteor_area_unhighlighted)

<a name="meteor_area_assigned"/>

#### meteor_area_assigned

Fires when a meteor area is assigned as the active observation target.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |

<a name="meteor_area_highlighted"/>

#### meteor_area_highlighted

Fires when a meteor area becomes highlighted.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |

<a name="meteor_area_unhighlighted"/>

#### meteor_area_unhighlighted

Fires when a highlighted meteor area loses its highlight.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |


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
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| page_id | The reference-guide page displayed on open |

<a name="click_dismiss_reference_guide"/>

#### click_dismiss_reference_guide

Fires when the player closes the reference guide.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| page_id | The reference-guide page displayed when closed |

<a name="zoom_reference_guide"/>

#### zoom_reference_guide

Fires when the player zooms into a reference-guide page.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| page_id | The zoomed page |

<a name="unzoom_reference_guide"/>

#### unzoom_reference_guide

Fires when the player zooms out of a reference-guide page.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| page_id | The unzoomed page |

<a name="select_reference_guide_tab"/>

#### select_reference_guide_tab

Fires when the player selects a tab in the reference guide.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| tab_name | Name of the selected tab |
| new_page_id | The page shown after the tab switch |

<a name="turn_reference_page"/>

#### turn_reference_page

Fires when the player turns a reference-guide page.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| direction | `LEFT` or `RIGHT` |
| new_page_id | The page shown after turning |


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

Fires when a logic puzzle is presented to the player.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| puzzle_info | List of objects, each with a `clue` field: the puzzle's clue texts |
| puzzle_id | Identifier of the puzzle |
| puzzle_contents | List of objects, each with a `row` field holding `name` and `coords`: the puzzle's provided row data (see [PuzzleRow](#puzzlerow)) |
| puzzle_properties | List of `DataProperties` values the puzzle requires the player to determine |

<a name="logic_puzzle_complete"/>

#### logic_puzzle_complete

Fires when the player completes a logic puzzle.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| puzzle_id | Identifier of the completed puzzle |

<a name="select_puzzle_cell"/>

#### select_puzzle_cell

Fires when the player selects a cell in the logic puzzle.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| tool_name | The active instrument (`Instruments` value) |
| star_id | The star currently in the selected cell slot, if any |
| value | The value currently in the cell, if any |

<a name="click_tool_load"/>

#### click_tool_load

Fires when the player loads a value from an instrument into the puzzle.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| tool_name | The instrument used (`Instruments` value) |
| star_id | The star currently selected on the monitor |
| value | The value loaded from the instrument |

<a name="transfer_value_to_cell"/>

#### transfer_value_to_cell

Fires when a value is transferred from the selected star into a puzzle cell.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| tool_name | The instrument used (`Instruments` value) |
| star_id | The star in the destination cell |
| value | The transferred value |
| source_star | The star the value was taken from |

<a name="click_submit_puzzle"/>

#### click_submit_puzzle

Fires when the player submits a completed logic puzzle.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| puzzle_id | Identifier of the submitted puzzle |
| puzzle_contents | List of objects, each with a `row` field holding `name` and `coords`: the puzzle state at submission |

<a name="logic_puzzle_accepted"/>

#### logic_puzzle_accepted

Fires when a submitted logic puzzle is accepted as correct.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| puzzle_id | Identifier of the accepted puzzle |

<a name="logic_puzzle_rejected"/>

#### logic_puzzle_rejected

Fires when a submitted logic puzzle is rejected.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| puzzle_id | Identifier of the rejected puzzle |
| incorrect_stars | List of objects, each with a `star_id` field: the stars in the incorrect rows |
| new_puzzle_contents | List of objects, each with a `row` field holding `name` and `coords`: the puzzle state after rejection |


<a name="Decoder"/>

### Decoder

1. [set_decoder_letter](#set_decoder_letter)
2. [submit_decoder_guess](#submit_decoder_guess)
3. [decoder_guess_accepted](#decoder_guess_accepted)
4. [decoder_guess_rejected](#decoder_guess_rejected)

<a name="set_decoder_letter"/>

#### set_decoder_letter

Fires when the player sets a letter in the satellite decoder.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| index | Position of the letter in the sequence (0-4) |
| letter | The letter set |
| new_sequence | The full decoder sequence after the change |

> **Note:** the logging method exists in `Logging.cs` but is not yet registered with the game-event system, so it does not fire in the shipped game. Wired up by C4.

<a name="submit_decoder_guess"/>

#### submit_decoder_guess

Fires when the player submits a decoder sequence as a guess.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| sequence | The submitted five-letter sequence |

> **Note:** the logging method exists in `Logging.cs` but is not yet registered with the game-event system, so it does not fire in the shipped game. Wired up by C4.

<a name="decoder_guess_accepted"/>

#### decoder_guess_accepted

Fires when a submitted decoder guess is correct.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |

> **Note:** the logging method exists in `Logging.cs` but is not yet registered with the game-event system, so it does not fire in the shipped game. Wired up by C4.

<a name="decoder_guess_rejected"/>

#### decoder_guess_rejected

Fires when a submitted decoder guess is incorrect.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |

> **Note:** the logging method exists in `Logging.cs` but is not yet registered with the game-event system, so it does not fire in the shipped game. Wired up by C4.


<a name="DocumentsPostIts"/>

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
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| document_id | Identifier of the received document (`DocumentIDs` value) |

<a name="click_view_document"/>

#### click_view_document

Fires when the player views a document they already have.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| document_id | Identifier of the viewed document (`DocumentIDs` value) |

> **Known defect (fixed by C3):** the `LogClickViewDocument` method currently emits `new_document_received`, so viewing a document is indistinguishable from receiving one. C3 makes it emit its own `click_view_document` event.

<a name="click_document_flip"/>

#### click_document_flip

Fires when the player flips a document over.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| document_id | Identifier of the flipped document (`DocumentIDs` value) |
| to_side | `FRONT` or `BACK`: the side now showing |

<a name="click_dismiss_document"/>

#### click_dismiss_document

Fires when the player closes a document.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |

> **Note:** the logger currently attaches no parameters to this event; adding `document_id` is marked as a TODO in `Logging.cs`.

<a name="postit_received"/>

#### postit_received

Fires when the player receives a new post-it.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| postit_id | Identifier of the received post-it (`PostItIDs` value) |

<a name="click_dismiss_postit"/>

#### click_dismiss_postit

Fires when the player dismisses a post-it.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| postit_id | Identifier of the dismissed post-it (`PostItIDs` value) |

<a name="grab_post_it"/>

#### grab_post_it

Fires when the player picks up a post-it to move it.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| postit_id | Identifier of the picked-up post-it (`PostItIDs` value) |

<a name="place_post_it"/>

#### place_post_it

Fires when the player drops a post-it onto a target.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| postit_id | Identifier of the placed post-it (`PostItIDs` value) |
| target_id | Where the post-it was placed: a `DocumentIDs` value, or `BOARD` for the board itself |
| correct_target | The correct target for this post-it (`DocumentIDs` value) |

<a name="post_it_match_accepted"/>

#### post_it_match_accepted

Fires when a placed post-it matches its target and is accepted.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| postit_id | Identifier of the matched post-it (`PostItIDs` value) |

<a name="post_it_match_rejected"/>

#### post_it_match_rejected

Fires when a placed post-it does not match its target.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| postit_id | Identifier of the misplaced post-it (`PostItIDs` value) |
| target_id | Where the post-it was placed: a `DocumentIDs` value, or `BOARD` |
| correct_target | The correct target for this post-it (`DocumentIDs` value) |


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
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| radio_frequency | The radio frequency at the start of the adjustment |

<a name="end_radio_adjust"/>

#### end_radio_adjust

Fires when the player stops adjusting the radio.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| radio_frequency | The radio frequency at the end of the adjustment |

<a name="radio_secret_found"/>

#### radio_secret_found

Fires when the player tunes the radio to a secret channel and uncovers a hidden message.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| message_id | Identifier of the secret message found |
| radio_frequency | The frequency of the secret channel |


<a name="Settings"/>

### Settings

1. [set_volume](#set_volume)
2. [toggle_fullscreen](#toggle_fullscreen)
3. [toggle_camera_drift](#toggle_camera_drift)

<a name="set_volume"/>

#### set_volume

Fires when the player changes the volume of an audio bus.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| audio_bus | The bus adjusted: `MASTER`, `VOICE`, `MUSIC`, or `SFX` |
| new_volume | The new volume level (float) |

> **Note:** the logging method exists in `Logging.cs` but is not yet registered with the game-event system, so it does not fire in the shipped game. Wired up by C4.

<a name="toggle_fullscreen"/>

#### toggle_fullscreen

Fires when the player toggles fullscreen mode.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| toggled | `ON` or `OFF`: the new fullscreen state |

> **Note:** the logging method exists in `Logging.cs` but is not yet registered with the game-event system, so it does not fire in the shipped game. Wired up by C4.

<a name="toggle_camera_drift"/>

#### toggle_camera_drift

Fires when the player toggles the camera-drift effect.

| Parameter | Description |
| --- | --- |
| event_sequence_index | Sequence index of this event within the session, assigned by the logger and increasing from 0 |
| client_time | UTC timestamp of when the event fired |
| client_offset | Local UTC offset (e.g. `-06:00`) at the time the event fired |
| user_id | Player user code assigned at session start; sent with the event upload and omitted if none is set yet |
| session_id | Unique identifier of this play session |
| app_id | Application identifier for Project Hercules (`ASTRO`) |
| app_version | Version of the game build that emitted the event |
| app_branch | Source-control branch the build was made from; omitted when unknown |
| log_version | Client logging format version; currently `1` |
| toggled | `ON` or `OFF`: the new camera-drift state |

> **Note:** the logging method exists in `Logging.cs` but is not yet registered with the game-event system, so it does not fire in the shipped game. Wired up by C4.


## Game State

A `game_state` snapshot is submitted alongside every event upload, so the data team can reconstruct a player's progress at any point in a session. The canonical schema defines 13 fields:

| Parameter | Description |
| --- | --- |
| current_level | The level the player is currently on |
| unlocked_tools | Names of the instruments the player has unlocked |
| unlocked_wavelengths | Wavelength filters the player has unlocked (`Wavelengths` values) |
| telescope_orientation | The telescope's orientation as a quaternion object with `x`, `y`, `z`, `w` fields |
| locator_proximity_level | The locator's current proximity level toward the target view |
| wavelength_setting | The wavelength filter currently selected for observation (`Wavelengths` value) |
| magnitude_setting | The current magnitude display mode: `ABSOLUTE` or `APPARENT` |
| id_points_needed | Identification points needed to complete the current challenge |
| id_points_earned | Identification points the player has earned |
| selected_star | The currently selected star as a [Star](#star) structure (empty when no star is selected) |
| logic_puzzle | The currently active logic puzzle: its `puzzle_id`, `puzzle_info` (clues), `puzzle_contents` (rows), and `puzzle_properties` |
| seconds_from_launch | Seconds elapsed since the game launched |
| documents | The documents the player currently possesses |

> **Known discrepancy (fixed by C2):** the current `Logging.cs` emits the pre-reconciliation key names `unlocked_filters`, `locator_proximity`, `wavelength_filter`, `magnitude_mode`, `points_needed`, and `points_earned`, and does not yet emit `seconds_from_launch` or `documents`. C2 renames the emitted keys to the canonical names above and adds the missing fields. The engine's `astro_known_gaps.json` declares this mismatch until then.

## Structures

<a name="star"/>

### Star

The `Star` structure, used as `star_data` in `click_select_star` and as `selected_star` in the game state:

| Parameter | Description |
| --- | --- |
| star_id | The star's display name (`StarIDs` value) |
| coordinates | Object with `right_ascension` and `declination` sub-objects holding the star's equatorial coordinates |
| distance | The star's distance |
| color | The star's color index |
| temperature | The star's surface temperature |
| visible_magnitude | The star's apparent magnitude through the visible filter |
| blue_magnitude | The star's apparent magnitude through the blue filter |
| infrared_magnitude | The star's apparent magnitude through the infrared filter |
| absolute_magnitude | The star's absolute magnitude |
| spectral_elements | Comma-separated string of the star's spectral element symbols (see `Elements`) |
| is_highlighted | Whether the star is currently highlighted on the monitor |

<a name="puzzlerow"/>

### PuzzleRow

A row of `puzzle_contents` data, used in the logic-puzzle events and in the game state's `logic_puzzle` object:

| Parameter | Description |
| --- | --- |
| name | The row star's display name, when the name property is provided to the player |
| coords | The row star's coordinates as a `"right ascension,\ndeclination"` string, when the coordinates property is provided |

> The schema template also defines `value`, `is_filled`, `color`, and apparent/blue/infrared magnitude fields for player-filled puzzle cells; the current logger only emits the provided `name` and `coords` data above.

## Enums

The following enumerations define the allowed values for the schema's identifier and mode fields.

<a name="starcategories"/>

#### StarIDs

The display name of a `CelestialAsset` found in `Assets/_Assets/Data/Sky/Stars`, plus the reserved pseudo-id `METEOR_AREA` for meteor-area objects. Current star values:

`2MASS0415`, `2MASS1237`, `2MASSJ0355`, `Acamar`, `Achernar`, `Adhafera`, `Ain`, `Alcyone`, `Aldebaran`, `Aldhibah`, `Algieba`, `Algol`, `Alioth`, `Alkaid`, `Almach`, `Alnilam`, `Alphard`, `Alpheratz`, `Altais`, `Altinak`, `Athebyne`, `Atik`, `Atlas`, `Azha`, `Beemim`, `Bellatrix`, `Betelgeuse`, `Chamukuy`, `Chertan`, `Chi Draconis`, `Chi Eridani`, `Chi Herculis`, `Cursa`, `DENIS0255`, `Delta Andromedae`, `Delta Persei`, `Denebola`, `Dubhe`, `Electra`, `Elnath`, `Eltanin`, `Epsilon Draconis`, `Epsilon Herculis`, `Epsilon Hydrae`, `Epsilon Persei`, `Eta Herculis`, `Gamma Herculis`, `Gamma Hydrae`, `Gamma Persei`, `Hatsya`, `Hyadum`, `Iota Draconis`, `Iota Herculis`, `Kappa Andromedae`, `Kornephoros`, `Lambda Draconis`, `Megrez`, `Menkib`, `Merak`, `Mintaka`, `Mirach`, `Mirfak`, `Mizar`, `Mu Andromedae`, `Mu Herculis`, `Muscida`, `Nu Draconis`, `Nu Eridani`, `Nu Hydrae`, `Omicron Tauri`, `Phecda`, `Phi Andromedae`, `Phi Eridani`, `Pi Andromedae`, `Pi Herculis`, `Pi Hydrae`, `Polaris`, `Ran`, `Rana`, `Ras Elased`, `Rasalgethi`, `Rastaban`, `Regulus`, `Rho Persei`, `Rigel`, `Sadr al Tauri`, `Saiph`, `Sarin`, `Sarir`, `Sceptrum`, `Shimu`, `Ta Tsun`, `Tabit`, `Talitha`, `Tania Australis`, `Tau Herculis`, `Tau4 Eridani`, `Theemin`, `Theta Draconis`, `Theta Herculis`, `Theta Hydrae`, `Thuban`, `Tianguan`, `Tiede 1`, `Upsilon Eridani`, `WISE0146`, `WISE0410`, `WISE1841`, `Xi Draconis`, `Xi Hydrae`, `Zaurak`, `Zeta Herculis`, `Zeta Hydrae`, `Zeta Persei`, `Zosma`

#### Wavelengths

`VISIBLE`, `BLUE`, `INFRARED`

#### Elements

Spectral elements, emitted as their chemical symbols: `H` (Hydrogen), `He` (Helium), `C` (Carbon), `Fe` (Iron), `Ca` (Calcium), `Na` (Sodium), `Mg` (Magnesium), `O` (Oxygen), `Ti` (Titanium), `Li` (Lithium)

#### Categories

Identification categories: `BRIGHTNESS`, `SPECTRAL_TYPE`, `ELEMENTS`, `HISTORICAL`, `SPECTRAL_TYPE_DWARF`, `LUMINOSITY` (the logger falls back to `NONE` when no category matches)

#### MagnitudeSettings

`ABSOLUTE`, `APPARENT`

> **Known defect (fixed by C2):** `Logging.cs` line 1410 currently emits `RELATIVE` instead of `APPARENT` when magnitude mode is apparent. `ABSOLUTE` and `APPARENT` are correct (David + Luke, 2026-12-15).

#### DocumentIDs

Identifiers of the documents in `Assets/_Assets/Data/Documents` (emitted as the document's title):

`1833`, `AnnoyingRadio`, `CMEDrawing`, `CouplePhoto`, `Cutoff`, `DadUrsaPostcard`, `Day1Cal`, `Day2Cal`, `Day2DadIcecubePostcard`, `Day2DocumentPuzzle`, `Day2Martha`, `Day2Question`, `Day2Question2`, `Day3Cal`, `Day3Dad`, `Day3DocumentPuzzle`, `Day3ElijahPostcard`, `Day3Question`, `Day4Cal`, `Day4DocumentPuzzle`, `Day4ElijahPostcard`, `Day4Letter`, `Day4Question`, `Day5Cal`, `Day5DocumentPuzzle`, `Day5Letter`, `Day5Postcard`, `Day5Question`, `Day6Astrid`, `DontPanic`, `ElijahHike`, `ElijahIntro`, `HerculesPostcard`, `Level1`, `Level2`, `Level4`, `MarthaGuilt`, `MiniLabors`, `NewspaperLetter`, `Panic`, `Puppet`, `RadioMonitor`, `RecoveryBoardLetter`, `Satellite`, `Seriously`

#### PostItIDs

Identifiers of the post-it documents that can be moved on the document board. These are drawn from the `DocumentIDs` set (the postcard documents):

`DadUrsaPostcard`, `Day2DadIcecubePostcard`, `Day3ElijahPostcard`, `Day4ElijahPostcard`, `Day5Postcard`, `HerculesPostcard`

#### Constellations

`URSA_MAJOR`, `ANDROMEDA`, `DRACO`, `ERIDANUS`, `HERCULES`, `HYDRA`, `LEO`, `ORION`, `PERSEUS`, `TAURUS`

#### Instruments

`PHOTOMETER`, `COLOR_METER`, `TEMPERATURE_METER`, `SPECTROMETER`, `PARALLAX`, `DECODER`, `COORDINATES`, `NONE`

#### DataProperties

Data types a puzzle or instrument can expose: `NAME`, `COORDINATES`, `COLOR`, `APPARENT_MAGNITUDE`, `ABSOLUTE_MAGNITUDE`, `MATERIAL_SPECTRUM`, `TEMPERATURE`, `DISTANCE`, `HISTORICAL_COORDINATES`, `HISTORICAL_APPARENT_MAGNITUDE`, `BLUE_MAGNITUDE`, `INFRARED_MAGNITUDE`, `HISTORICAL_COLOR`, `COLOR_INDEX`

#### AudioBuses

`MASTER`, `VOICE`, `MUSIC`, `SFX`

#### DocumentSides

`FRONT`, `BACK` (used by `click_document_flip`'s `to_side`)

#### ToggleStates

`ON`, `OFF` (used by `toggle_spectral_element`'s `toggle`, and by `toggle_fullscreen` / `toggle_camera_drift`'s `toggled`)

Additional small value sets are documented inline with their events: page-turn directions `LEFT` / `RIGHT` (`turn_reference_page`) and the post-it target `BOARD` (`place_post_it`, `post_it_match_rejected`).
