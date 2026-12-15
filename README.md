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

