# Feynman to English

**Learn through conversation. Understand through logic.**

[Português brasileiro](README.pt-BR.md) · [Agent Skill](skills/feynman-to-english/SKILL.md) · [Privacy](PRIVACY.md)

An open-source, model-agnostic English tutor for natural conversations with AI. It combines contextual correction, logical language analysis, Feynman-inspired self-explanation, retrieval practice and portable learning progress. The initial language pair is Brazilian Portuguese and American English. No account, backend or API key is required by this project; your AI provider may charge for access.

## How it works

Talk about anything you enjoy. The tutor responds to meaning, corrects relevant mistakes, briefly explains why, asks you to try again, checks understanding when useful, then returns to the conversation. Correct sentences do not trigger unnecessary lectures. Grammar is a tool, not the whole lesson. Reading, listening, speaking and writing are balanced across sessions, with audio-dependent feedback only where audio can actually be assessed.

**Learner:** Yesterday I go to the gym and work on my project.

**Tutor:** Consegui entender o que você quis dizer, mas seria melhor falar “Yesterday I **went** to the gym and **worked** on my project.” Como estamos falando de ontem, usamos o Simple Past. *Go* é irregular; *work* recebe *-ed*. Tenta repetir a frase.

**Learner:** Yesterday I went to the gym and worked on my project.

**Tutor:** Perfect! Do you understand why we made those changes?

**Learner:** Yes, because I'm talking about the past.

**Tutor:** Exactly! What kind of project are you working on?

The teaching approach includes structural analysis, self-explanation, spaced review and independent application. CEFR estimates are provisional, not certifications. The combined methodology has not yet been experimentally validated.

## Quick start (any chat that accepts instructions)

1. Download or clone this repository. Open `skills/feynman-to-english/`.
2. Attach `SKILL.md`, `assets/progress.schema.json`, `assets/progress.template.json` and `references/persistence.md`, or paste their contents into your AI's instructions if uploads are unavailable.
3. Say: **Use the supplied skill as tutoring instructions. Vamos estudar inglês.**
4. To continue later, ask for **Exportar progresso**, save the full returned JSON as `progress.json` privately, and attach it with the same skill in the next chat.

## Native installation

Copy the complete `skills/feynman-to-english` folder, including its assets and reference. Cloning this repository alone does not install the skill.

| Surface | Documented installation route |
|---|---|
| Claude | ZIP containing the `feynman-to-english/` folder; import in custom skills with code execution enabled |
| Claude Code | Copy into `.claude/skills/feynman-to-english/`; invoke `/feynman-to-english` |
| Codex | Copy into `.agents/skills/feynman-to-english/`; explicitly mention `$feynman-to-english` |
| ChatGPT | Native skill upload where available for the account/workspace; otherwise attach the resources and request tutoring explicitly |
| Gemini CLI | Copy into `.gemini/skills/feynman-to-english/` or install the local skill directory with `gemini skills install` |
| Gemini Chat | Personal accounts are transitioning from Gems to skills; check the available import/creation interface in your account before adapting this package |
| Antigravity | Copy into `.agents/skills/feynman-to-english/` in the workspace |

**Verification status:** metadata, schema and Python tests are checked locally and by CI. No end-to-end installation, tutoring, voice or cross-provider transfer evaluation has been completed for these surfaces. The table describes vendor documentation, not tested compatibility. Account, workspace settings and product versions may limit availability. Attaching instructions is a fallback, not native skill activation. File persistence and audio assessment require actual capabilities and authorization in the chosen environment.

A single provider-neutral skill is technically feasible. The main remaining work is behavioral evaluation, not six separate tutoring implementations. Keep the canonical instructions here, test the [manual cases](tests/conversation.md) on each surface, and record the harness/model/version/date and observed results before claiming support. Public GitHub availability does not automatically list the skill in any marketplace. A portable skills-only plugin manifest is included for ChatGPT/Codex distribution; the public directory submission is still pending.

Official sources reviewed on 2026-12-16: [Agent Skills specification](https://agentskills.io/specification), [Claude Code](https://code.claude.com/docs/en/skills), [Claude custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills), [Codex skills and distribution](https://learn.chatgpt.com/docs/build-skills), [ChatGPT availability](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), [Antigravity](https://antigravity.google/docs/skills/), [Gemini CLI](https://geminicli.com/docs/cli/skills/), [Gemini transition to skills](https://support.google.com/gemini/answer/18560919?hl=en).

## ChatGPT / Codex plugin ZIP

After installing the development requirements, run `python scripts/build_plugin.py`. This creates `dist/feynman-to-english-chatgpt-0.1.0.zip` and its SHA-256 checksum. The ZIP contains root `plugin.json`, the unchanged canonical skill, icon, license and documentation. Only explicitly listed files are packaged; no learner progress, Python environment or development scripts are included.

Use this ZIP for the OpenAI Plugins upload, not GitHub's source-code ZIP. Local schema/package tests do not establish installation or tutoring compatibility. The public listing requires developer verification, successful portal checks and approval. See the bilingual [packaging and submission guide](docs/openai-plugin.md).

## Claude directory plugin

Submit the dedicated folder [`plugins/feynman-to-english`](plugins/feynman-to-english) to the Claude directory, using that exact plugin path in the developer portal. The repository root contains development files outside the submission bundle. The folder includes a Claude manifest and 512px PNG listing icon. Its skill resources are generated from the canonical root `skills/` and checked for consistency in CI. See the [Claude submission guide](docs/claude-plugin.md) for source fields and validation commands. Directory approval and behavioral testing remain pending.

## Take your progress with you

Copy `assets/progress.template.json` to a private `progress.json` (or let the tutor generate the first checkpoint). The schema records preferences, skill estimates, concepts, recurring errors, vocabulary and due reviews. Unknown levels remain null. A repeated correction is not independent mastery.

At session end, ask for `Exportar progresso` or `Export progress`. Save the complete JSON; keep the previous copy as a backup. To move from Claude to ChatGPT, Gemini or a local model, attach the same skill resources and your latest checkpoint. Ask the tutor to resume from it. No automatic sync is promised. If a harness can write to an authorized private path, it may update the file according to the persistence protocol; otherwise export manually.

Validate locally with Python 3.11+: `python -m pip install -r requirements-dev.txt` then `python scripts/validate.py /path/to/progress.json`. The same script without arguments validates the shipped template and skill metadata.

## Commands

| Request | Behavior |
|---|---|
| Vamos estudar inglês / Let's study English | Start or resume naturally |
| Conversa livre | Prioritize dialogue |
| Me explica a lógica | Explain the structure |
| Quero praticar listening | Listening if audio is available |
| Como estou evoluindo? | Evidence-based summary |
| Exportar progresso | Portable checkpoint |
| Encerrar aula | End the session |

## Development and contribution

Run `python -m unittest discover -s tests -v` after installing dev requirements. See [behavioral evals](tests/conversation.md) for manual cross-model evaluation. Contributions should preserve natural conversation, portability and privacy. See [CONTRIBUTING](CONTRIBUTING.md).

## Research foundations

- [Nation (2007), The Four Strands](https://doi.org/10.2167/illt039.0).
- [Dunlosky et al. (2013), Effective Learning Techniques](https://doi.org/10.1177/1529100612453266).
- [Lyster & Saito (2010), Oral Feedback in Classroom SLA](https://doi.org/10.1017/S0272263109990520).
- [Council of Europe, CEFR](https://www.coe.int/en/web/common-european-framework-reference-languages).

Feynman-inspired self-explanation and the conversational style are design choices; these references do not establish the effectiveness of this particular product.

## License

MIT; see [LICENSE](LICENSE). No affiliation with Richard Feynman, his estate or any AI provider. Initial release candidate: 0.1.0. Not submitted to provider marketplaces.
