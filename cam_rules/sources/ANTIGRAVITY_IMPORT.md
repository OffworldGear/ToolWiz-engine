# Source: the owner's Antigravity (Gemini) rules

The owner keeps Fusion CAM skills for Antigravity under `C:\Users\matti\.gemini\`, notably
`config\skills\fusion-hard-metals-cam\`. The owner says they "may or may not be well vetted". A separate review reads
them on the shop PC (read only) and decides keep / fix / drop for each.

Status of this file: **slot open.** Nothing has been imported yet.

## Import rules

- Every imported rule starts as `proposed` with source `antigravity:<file path relative to .gemini>`, unless the
  review found Autodesk or vendor backing, in which case it is `provisional` and cites that source too.
- A rule that conflicts with a `vetted` rule here is not imported; the conflict is listed below for the owner.
- No secrets, API keys or machine-specific paths are copied.
- Hard-metal numbers (titanium, stainless, nickel) are not imported as numbers: speeds and feeds come from ToolWiz or
  the maker (CAM-FEED-001). The reasoning behind them may be imported as a rule.

## Entry format

```markdown
### AG-NNN: short title
- **File:** antigravity:<path>
- **Verdict:** keep | fix | drop
- **Reason:** why, in a line or two
- **Imported as:** rule ID (with status), or "not imported"
```

## Reviewed entries

_None yet._

## Conflicts for the owner

_None yet._
