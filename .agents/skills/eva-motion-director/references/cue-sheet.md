# Cue sheet (v0.1)
Use seconds, starting at zero. Each row is contiguous on the main picture timeline; overlapping audio inside a shot is described in the audio notes, not with overlapping rows. Use UTF-8 JSON. All values shown are examples.

Root keys:
- `duration_s`: positive seconds (number).
- `beats`: non-empty array. Each beat includes these fields:
  - `start_s`, `end_s`: finite numeric seconds. End strictly greater than start.
  - `action`, `focus`, `motion`, `lighting`, `camera`, `screen_text`, `speech`, `audio_intent`: nonempty text. Write "none" for an intentional absence; don't leave an unexplained blank.
  - `sound_events`: array, possibly empty. Each event has `at_s` (seconds within the beat), `type` (effect, music, voice, ambience, silence), `purpose`, `source` (identifier only; do not include private filesystem paths or tokens), and `rights` (original, authorized, unknown, or not_applicable). Unknown rights are a blocking issue; silence is not_applicable.

A pass means only that the plan meets structural constraints. The editor must assess artistic fit, real asset license and final rendered audio/video. This validator performs no network access, playback or file writes.
