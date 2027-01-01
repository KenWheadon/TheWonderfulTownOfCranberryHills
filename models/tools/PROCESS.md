# Process improvements — Ken's picks, 2027-01-01

## Keep / do
- **Prediction rounds (Muse):** sealed predictions before Ken's dictation, every
  chapter. Muse self-reviews and flags bad things to save Ken usage. Claude does
  NOT self-review (wasted usage).
- **Recurring notes -> panel guide + validation script:** every note class should
  happen once; distill rounds into PANEL-GUIDE.md and machine-checkable validation.
- **Definition of done per chapter** (below) so no agent re-derives process or
  skips verification.
- **Prompt caching awareness:** stable instructions/specs first, changing material
  last; keep AGENTS.md lean, detail in files read on demand.
- **Smaller context per agent:** sub-agents get spec + relevant files only, not
  whole project history. (Claude platform also improving this.)
- **Offload to Muse:** reviews, wiki/site, social, research, specs — Claude budget
  only on building.
- **Burned-in page numbers on review PDFs:** big visible page number on every
  review page (e.g. "85") so dictated notes reference exact pages.
- **Asset library:** every prop/set built once, catalogued with thumbnail, reused;
  no rebuilding the same kitchen five times.

## Declined
- Episode upload automation / YouTube scheduling via Buffer (Buffer can't post to
  YouTube automatically; Ken uploads episodes himself).
- Claude self-review rounds (usage).

## Chapter definition of done
1. Script locked (Ken-approved beats; draft lines marked)
2. Rough PDF rendered (phone-review tier, burned-in page numbers)
3. Muse prediction review sealed
4. Ken notes dictated and pushed to review-notes file
5. Implementation done; verified against notes (full-page high-res checks for
   visual claims, never thumbnails)
6. Print render (300 dpi) + chapter PDF in repo
7. Wiki/site updated on next pull; merges checked (0 open PRs)
