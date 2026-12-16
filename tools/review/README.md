# Review PDF

Regenerates `docs/JennyWiley_UCI_v<rev>_Review.pdf`: a cover, a "what changed" section, one
page per screen with a notes area, and the still-open items with answer lines — for the
customer to print and mark up.

```
node tools/review/capture-screens.js      # screenshots every screen into tools/review/shots/
python3 tools/review/build-review-pdf.py  # lays out the PDF into docs/
```

`capture-screens.js` needs Playwright and a Chrome binary; paths are at the top of the file.
`build-review-pdf.py` needs reportlab. The `shots/` folder is not committed.

For each revision, edit the data block at the top of `build-review-pdf.py`:

| Edit | What it is |
|---|---|
| `REV`, `DATE`, `OUT` | version, date and output filename |
| `CHANGES` | `(source, comment, what was done)` for each review comment answered |
| `OPEN` | `(title, body)` for each item still waiting on someone |
| `SCREENS` | `(image, section, title, when, what, to-confirm note)` per page, in reading order |

Add a screen by capturing it in `capture-screens.js` and adding a row to `SCREENS`; the
contents list, page numbers and screen numbering all follow from there.
