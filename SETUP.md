# Refreshing your existing GitHub profile

This package is designed for your existing public profile repository:
https://github.com/lbrenman/lbrenman

## What's included

- `README.md` — redesigned profile page based on the career history and project links in your current README.
- `assets/engineering-header.svg` — custom dark technical banner.
- `.github/workflows/snake.yml` — daily contribution-snake generation to the `output` branch.
- `.github/workflows/profile-3d.yml` — daily 3D contribution visualization.
- `REVIEW-NOTES.md` — what was carried forward and what to verify.

## Safe installation

1. Download and unzip this package.
2. Open your existing `lbrenman/lbrenman` repository.
3. Download a copy of your current `README.md` first, so you have an easy rollback.
4. Upload/replace `README.md` and add the `assets` and `.github/workflows` directories from this package.
5. In **Settings → Actions → General → Workflow permissions**, select **Read and write permissions** and save.
6. Open **Actions** and manually run both workflows once.
7. After the snake workflow completes, the animated snake should be published on the `output` branch. The 3D workflow should create `profile-3d-contrib` SVGs on `main`.

No personal access token is required for these workflows when the repository's built-in `GITHUB_TOKEN` has the permissions above.

## Before publishing

- Check the professional wording and timeline for accuracy.
- Review every featured project and decide whether it should remain prominent.
- Some profile statistics are delivered by third-party services and can be temporarily unavailable or rate-limited.
- Contribution visualizations reflect GitHub's contribution data; they do not represent all work performed.
- This package does not change any other repositories.
