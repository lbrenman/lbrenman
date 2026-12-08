# How this profile repository works

The profile page is `README.md` in https://github.com/lbrenman/lbrenman.

## Files

- `README.md`: the profile page.
- `assets/header-wabi-sabi-{light,dark}.svg`: header banner.
- `assets/h-*.svg`, `assets/card-*.svg`, `assets/btn-*.svg`: section headings, featured project cards and contact buttons. Each has a light and a dark version, picked with `<picture>` and `prefers-color-scheme`.
- `assets/history-{light,dark}.svg`: the GitHub history timeline. Generated; don't edit by hand.
- `scripts/history.py`: draws the timeline from the GitHub search API. Run `python3 scripts/history.py` to redraw locally.
- `.github/workflows/history.yml`: redraws the timeline every day and commits it if anything changed. It can also be run by hand from the Actions tab.
- `assets/engineering-header.svg`: the previous navy banner, kept for reference.

## Requirements

In **Settings → Actions → General → Workflow permissions**, keep **Read and write permissions** selected so the workflow can commit the timeline. No personal access token is needed.

## Notes

- The timeline's topic colours come from words in each repository name (for example `mcp`, `agent`, `codespace`, `esp32`), set in `KINDS` in `scripts/history.py`.
- The `output` branch was used by the retired contribution-snake workflow and can be deleted.
