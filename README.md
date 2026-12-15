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
