# Divyanshu Kumar — Personal Portfolio

Personal engineering portfolio hosted at https://divyanshuk10.github.io/ using GitHub Pages.

## Structure

- `index.html` — accessible, responsive portfolio homepage with inline CSS and a small year script.
- Legacy YouFuel files remain in the repository for now and are not needed by the new homepage. Clean them up only after auditing dependencies and confirming deployment.

## Development

Open `index.html` in a browser or serve the repository with `python3 -m http.server 8000`. No build step or package dependencies are needed.

## Deployment

The default branch is `master`. Changes are proposed on `redesign/portfolio-2026`. Review and merge the pull request when ready; GitHub Pages should be configured to deploy from `master` at the repository root. Confirm under Settings → Pages. If the site is hosted via GitHub Actions, verify the workflow before merging.

## Before launch

- Confirm all biography, role and experience content.
- Add verified project case studies and links, if available.
- Add contact links only with owner approval.
- Test mobile navigation, keyboard access, metadata, and Lighthouse scores.
- Remove unused legacy assets in a separate cleanup change.
