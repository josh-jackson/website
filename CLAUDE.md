# pmadlab.com — instructions for Claude

This is Josh Jackson's lab website (Personality Measurement and Development Lab, WashU), live at **https://pmadlab.com** (also https://pmdlab.netlify.app). It is a Quarto website, written in Markdown and built with RStudio/Quarto.

## Layout
- `_quarto.yml` site settings: navbar, theme (`lux`), `styles.css`, the pea-pod image in the margin (`peas.png`), and `resources` (files copied into the built site as-is).
- Pages: `index.qmd` (Home), `pubs.qmd` (Publications), `findings.qmd` (Recent Findings), `projects.qmd` (Current Projects), `members.qmd` (Members), `about.qmd`.
- `Jackson_CV.pdf` the CV, linked from the navbar ("CV") and from the Publications page.
- `CNAME` holds `pmadlab.com`. It's listed under `resources` so `quarto render` doesn't delete it from `_site/`. Keep it.
- `_site/` is the built site and IS committed. It is what gets deployed.

## The CV and publications come from the lab vault
The source of truth is `CV.md` in the PI's Obsidian vault:
`~/Library/Mobile Documents/iCloud~md~obsidian/Documents/Pmad lab/CV/`
(`zsh CV/build-cv.sh` in the vault builds `Jackson CV.pdf`.) Never edit publications by hand here. Edit `CV.md` in the vault, then:

1. `cp ".../Pmad lab/CV/Jackson CV.pdf" Jackson_CV.pdf`
2. `python3 update-pubs.py` regenerates `pubs.qmd` from the CV's "Peer-Reviewed Publications" and "Peer-Reviewed Chapters" sections. Entries are written as `138\.` paragraphs, not a Markdown list, because a list would renumber them.
3. `quarto render`

## Making changes
1. Edit the `.qmd` files or `_quarto.yml`.
2. `quarto render` (whole site) and check the pages. Serve `_site/` locally (`python3 -m http.server --directory _site`) and look at them in a browser.
3. Commit (including `_site/`) and `git push origin main`.

## Deploying
Pushing to GitHub only deploys if Netlify is linked to this repo (Netlify site settings → Build & deploy → Link repository: no build command, publish directory `_site`). If it isn't linked yet, the PI deploys by hand: drag `_site/` onto the site's Deploys page at app.netlify.com, or run `quarto publish netlify --no-prompt` (Quarto has his Netlify login stored on his Mac, so Claude can run this too; without `--no-prompt` it stops at an interactive "Publish update to:" question). `_publish.yml` already points that command at the right Netlify site (its default name is ubiquitous-taiyaki-12d2d6.netlify.app, which is the same site as pmadlab.com). Keep that file. After deploying, check the change on https://pmadlab.com. For example, `curl -sI https://pmadlab.com/Jackson_CV.pdf` should return 200.

The domain was bought at GoDaddy; DNS is on Netlify (nsone name servers). Don't change DNS. `pmdlab.wustl.edu` does NOT point here (WashU marketing would have to approve it).

## Style
- The PI's name is bold in citations (`**Jackson, J. J.**`). `\*` = mentored grad student/postdoc, `\*\*` = mentored undergrad.
- Keep pages plain and short. Ask before restructuring navigation or changing the theme.
