# EVA Motion Director

**Version 0.1.0 · MIT licensed · Created by Ksenia Golubeva (Ксения Голубева).**

A portable, tool-agnostic agent skill for directing and reviewing short-form video, animation and motion graphics. It makes visual and audio decisions explicit before rendering and checks the actual result after rendering.

## What it provides

- A structured directing workflow: creative brief → timed cues → production → export review.
- Intentional use of the creator's authorized sound catalog, including where silence works better than an effect.
- A local, dependency-free JSON cue-sheet validator, an illustrative example, and regression tests.
- A verification checklist for mobile readability, sound, framing and render integrity.

It does not render video by itself, access social accounts, include media samples, require an API key, or promise audience reach. The validator checks structure and declared permissions, not actual media rights or aesthetic quality.

## Try locally

1. Download/extract this repository or clone it: `git clone https://github.com/kskorneeva1-cmd/eva-motion-director.git`.
2. Open that directory in Codex and ask: “Use $eva-motion-director to plan a 15-second product reveal. Show the cue sheet first.”
3. To use it in another Codex project, copy the folder `.agents/skills/eva-motion-director` into that project's `.agents/skills/` directory.
4. Optional local check (Python 3; no dependencies):

```sh
python3 .agents/skills/eva-motion-director/scripts/check_cues.py examples/product-reveal.json
python3 -m unittest discover -s tests -v
```

A passing sample does not imply a rendered video exists. The sample contains descriptive references, not sound recordings.

## Репозиторий для русскоязычных пользователей

Скилл помогает построить монтажный план до рендера: кому адресован ролик, что зритель видит на каждом отрезке, как движется объект, где звук, где пауза. После рендера агент проверяет точный файл, а не только черновой сценарий. Он подбирает звуковые эффекты из доступной разрешённой медиатеки, но не вставляет их механически под каждый переход.

Чтобы попробовать, откройте папку в Codex и напишите: «Используй $eva-motion-director, сделай режиссёрский лист для 15-секундного ролика». Скрипт проверки можно запустить отдельно по командам выше; он не требует платного API.

## Scope and contribution

Contribute anonymized examples and reproducible issues; do not include client recordings, copyrighted media, credentials, or personal account information. Use the issue tracker. Before accepting a contribution, review both rights and test results. No automated publishing or external service calls are included.

References: [OpenAI skill documentation](https://developers.openai.com/plugins/build/skills), [Agent skill testing](https://developers.openai.com/blog/eval-skills). 

## License and provenance

[MIT](LICENSE) applies to the independently written instructions, sample data and validator code in this repository. This project was inspired in part by the director workflow presented by AI Surfers (@aisurfers.official); its original prompt and third-party media are not included or licensed here. No affiliation or endorsement is implied. Rights to any media used in a real project must be checked separately.
