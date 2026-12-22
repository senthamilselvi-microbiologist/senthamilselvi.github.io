# Senthamil Selvi Poongavanam · Portfolio V17 · Forest green and gold

Extract the whole archive. Double-click **index.html** to preview the finished site. It works offline. The DOI links, external profiles and optional Crossref lookup require internet access.

## Publish

Upload only the root index.html to the GitHub Pages publishing folder where the old index.html lives. Keep the development files locally. The generated page includes all scripts, fonts, images, full-resolution figures, CV and research statement. The editor appears in the footer only when opened as a local file.

## Customize the site

Edit the files in src and run the build from this directory. The build overwrites index.html, so keep any separate editor downloads in another folder until you have imported them.

- src/template.html contains the page sections, introduction and accessible dialog markup. The @@ markers are filled during the build.
- src/css/timeline.css styles the publication markers and cards. src/js/timeline.js measures the displayed papers after filtering and updates progress as you scroll.
- src/css/publication.css controls the centered reader, scrolling area, typography and mobile layout. The base, graphics and theme styles are applied before this file.
- src/js/app.js handles publication details, gallery, search, filters and navigation. motion.js handles wheel scrolling and animations. graphics.js draws the summary charts.
- src/js/references.js and studies.js contain the original references, summaries and diagram data. Keep their order aligned with the records in app.js. runtime.js resolves embedded files and connects the local editor.
- src/editor.html is the embedded editor template. src/papers.json stores additional articles.
- src/assets contains original and optimized images and two PDFs. src/fonts contains the web fonts.

Build with Python 3.9 or later. No packages are required for the build. Use python3 instead of python if needed.

    python build.py

## Add a publication

Open the finished page locally, select Manage publications at the bottom, enter a DOI and the article details, then select Add article and Download updated index.html. Verify the downloaded page before publishing.

To carry these additions back to your source project, place the downloaded HTML beside build.py under the name updated.html. Back up src/papers.json first. This command replaces the additions list with the one in updated.html and rebuilds index.html.

    python build.py --import-papers updated.html

## Checks

From this directory, run the following optional tests with Node.js 20 or later. The sample content test assumes the original 21 articles and an empty additions list.

    node tests/content.js
    node tests/wheel.js
    node tests/timeline.js
    node tests/motion.js

For browser layout checks on four screen sizes in both colour themes, use the optional Python Playwright test.

    python -m pip install playwright
    python -m playwright install chromium
    python tests/layout.py
