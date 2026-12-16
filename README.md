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
