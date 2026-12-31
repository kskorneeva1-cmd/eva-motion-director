#!/usr/bin/env python3
"""Read-only validation of a cue-sheet JSON. This never verifies a media license."""
import argparse
import json
import math
from pathlib import Path

FIELDS = ("action","focus","motion","lighting","camera","screen_text","speech","audio_intent")
TYPES = {"effect","music","voice","ambience","silence"}
RIGHTS = {"original","authorized","unknown","not_applicable"}
EPS = 1e-6

def number(value):
    if type(value) not in (int,float):
        return False
    try:
        return math.isfinite(value)
    except OverflowError:
        return False

def nonempty(value):
    return isinstance(value,str) and bool(value.strip())

def validate(data):
    errors = []
    if not isinstance(data,dict):
        return ["root must be an object"]
    duration = data.get("duration_s")
    if not number(duration) or duration <= 0:
        errors.append("duration_s must be positive finite seconds")
    beats = data.get("beats")
    if not isinstance(beats,list) or not beats:
        return errors + ["beats must be a non-empty array"]
    previous_end = 0.0
    for i, beat in enumerate(beats,1):
        label = f"beat {i}"
        if not isinstance(beat,dict):
            errors.append(f"{label}: expected object")
            continue
        a,b = beat.get("start_s"),beat.get("end_s")
        times_ok = number(a) and number(b) and a >= 0 and b > a
        if not times_ok:
            errors.append(f"{label}: invalid start/end seconds")
        else:
            if abs(a - previous_end) > EPS:
                errors.append(f"{label}: gap or overlap in main timeline")
            previous_end = b
        for field in FIELDS:
            if not nonempty(beat.get(field)):
                errors.append(f"{label}: missing {field}")
        events = beat.get("sound_events")
        if not isinstance(events,list):
            errors.append(f"{label}: sound_events must be an array")
            continue
        for j,event in enumerate(events,1):
            prefix = f"{label} sound {j}"
            if not isinstance(event,dict):
                errors.append(f"{prefix}: expected object")
                continue
            t = event.get("at_s")
            if not number(t) or (times_ok and not (a <= t < b)):
                errors.append(f"{prefix}: timestamp must be inside beat")
            kind,rights = event.get("type"),event.get("rights")
            if not isinstance(kind,str) or kind not in TYPES:
                errors.append(f"{prefix}: invalid type")
            if not isinstance(rights,str) or rights not in RIGHTS:
                errors.append(f"{prefix}: invalid rights value")
            elif rights == "unknown":
                errors.append(f"{prefix}: rights unresolved")
            elif kind == "silence" and rights != "not_applicable":
                errors.append(f"{prefix}: silence rights must be not_applicable")
            elif kind != "silence" and rights == "not_applicable":
                errors.append(f"{prefix}: audio needs declared rights")
            for key in ("source","purpose"):
                if not nonempty(event.get(key)):
                    errors.append(f"{prefix}: missing {key}")
    if number(duration) and abs(previous_end-duration) > EPS:
        errors.append("timeline does not end at duration_s")
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cue_sheet",type=Path)
    args = parser.parse_args()
    try:
        # Keep validation local and bounded. No embedded paths are resolved.
        if args.cue_sheet.stat().st_size > 1_000_000:
            raise ValueError("cue sheet exceeds 1 MB")
        data = json.loads(args.cue_sheet.read_text(encoding="utf-8"))
    except (OSError,ValueError,RecursionError) as exc:
        print(json.dumps({"status":"FAIL","errors":[str(exc)]},ensure_ascii=False))
        return 2
    errors = validate(data)
    print(json.dumps({"status":"FAIL" if errors else "PASS","scope":"structure only; media and rights not verified","errors":errors},ensure_ascii=False))
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
