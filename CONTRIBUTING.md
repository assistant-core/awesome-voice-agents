# Contributing

Thanks for helping keep this list useful. It is curated: we would rather list fewer projects that people can build on than everything with "voice" in its name.

## What belongs here

- Projects, models, datasets, services and guides that help someone **build, run or evaluate a voice agent**.
- Open source first. Commercial services go in the commercial sections and need a public product or docs page.
- Active projects. A new GitHub repository should have commits in the last 12 months and must not be archived. Older projects that are still common references (Whisper-era tools, early speech-to-speech models) can stay.
- Vietnamese models and datasets are welcome even when small, because there are few of them.

We leave out: landing pages without docs or an API, wrappers that add little to the project they wrap, and anything that imitates a real person's voice without consent.

## Adding an entry

1. Pick the most specific section. If nothing fits, say so in the pull request; don't create a section for one entry.
2. Add a row in the same format as its neighbours:

   ```markdown
   | [Name](https://github.com/owner/repo) | ![GitHub stars](https://badgen.net/github/stars/owner/repo) | What it does, in one or two plain sentences. Licence if the weights are non-commercial. |
   ```

   - For a repository, use its current `owner/repo` (GitHub redirects renamed repositories, but the badge doesn't).
   - For a Hugging Face model or dataset, put `Hugging Face` in the Stars column; for any other link, put `–`.
3. Write the description yourself. Say what it is and why an agent builder would care; skip "state-of-the-art", "blazing fast" and emoji.
4. Mention the licence when the weights are more restrictive than the code (for example CC-BY-NC or a custom model licence).
5. Add new rows at the end of the table unless the section is ordered by another rule.

## Pull requests

- One topic per pull request, with a line on why each entry belongs here.
- The link check in CI must pass. Run it locally with [lychee](https://github.com/lycheeverse/lychee):

  ```bash
  lychee --config lychee.toml README.md
  ```

- Removing a dead or archived project is as welcome as adding a new one.

By contributing you agree to release your contribution under [CC0 1.0](LICENSE).
