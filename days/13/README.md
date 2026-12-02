# Cahiers Q&A 📚

Ask ten scanned 2026 issues of *Cahiers du cinéma* questions in English, Chinese or French, and get answers with the issue and page for every claim.

This page shows the design, a demo video and how it works. The working Q&A is private, because the magazine is copyrighted: nothing from the issues (text or data) is published here, only the covers. Message me if you'd like to try it.

## How it works

1. **Scan**: ten issues, about 1,000 pages; each spread is cut into left and right pages.
2. **OCR**: Apple Vision on the Mac reads the French text and keeps every line's position.
3. **Reading order**: multi-column pages are re-sorted column by column; drop caps are reattached.
4. **Tagging**: every line is labelled (title, body, caption, credits, byline, header, ad…) so only real text is indexed.
5. **Segmenting**: the table of contents and headings give 678 articles in 20 sections, with their authors.
6. **Names**: 2,184 people and 609 films, with Chinese names from Wikidata.
7. **Index**: 4,233 passages searched in the browser with MiniSearch.
8. **Ask**: Claude uses the page's own search tools, reads the articles, and answers with citations.

## Files

- `index.html`: the page
- `covers/`: the ten covers
- `demo.mp4`, `demo.jpg`: the demo video

An unofficial personal reading tool, not affiliated with *Cahiers du cinéma*.
