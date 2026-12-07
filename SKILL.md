---
name: report-format-standard
description: Create or revise Chinese technical reports and scientific figures using a clear single-column scholarly style, FangSong Chinese and Times New Roman Latin/numbers. Apply when the user requests this style or adopts it as a preferred report format. Explicit user requirements and mandatory publication templates take precedence. Supports Word, PDF and HTML; does not govern ordinary chat replies or application interfaces.
license: MIT
---

# Report Format Standard / 报告与科研图表格式

Use a consistent, readable single-column style for report documents and their scientific figures. This is a presentation skill; it neither chooses scientific models nor supplies experimental evidence.

## Workflow

1. Honor the user's current requirements, required publication template and language. Apply this skill as the default only where those leave room for style choices.
2. Read [the format specification](format-specification.md). Use FangSong for Chinese, Times New Roman for Latin letters and numbers, a single-column page and restrained scientific figures.
3. Use the document-generation and rendering tools available in the current agent. All references are relative; this skill does not require a particular operating system, plugin or private directory.
4. Adapt section structure and figure layout to the actual task. The example contains synthetic illustration data only; never reuse it as a measured or simulated research result.
5. Render and inspect the final artifact. Check fonts, editable equations, tables, axes, legends, captions and pagination at the final delivery size.

## Essential rules

- Single-column scholarly layout, inspired by the clarity of engineering papers. It is not an official IEEE submission template and does not impose double columns.
- Chinese text in FangSong; Latin text, numbers and supported mathematical symbols in Times New Roman. If unavailable, report the substitution and use a user-approved alternative; never claim the requested font was used without checking. Do not bundle proprietary font files.
- Word equations must remain editable. Render LaTeX or native mathematical notation correctly for HTML/PDF; do not expose unrendered formula markup as final typography.
- Use black reference curves, blue estimates and red errors by default, with line styles/markers that also distinguish them in monochrome.
- Prefer Chinese plot labels when the report is Chinese. Always show physical quantities and units, the definition of the time axis and the reference used to form errors.
- Keep figures and captions together. Do not shrink text to conceal overflow. Split long tables or figures into meaningful parts.
- Preserve standalone high-resolution PNG and vector PDF figures when figures are requested. Deliver document types requested by the user rather than adding unwanted formats.
- Reuse style, never previous project identifiers, observations, results, conclusions or acceptance criteria.

## Supporting resources

- [Detailed specification](format-specification.md)
- [Synthetic visual example](preview.html)
- [Matplotlib style](report.mplstyle)
- [Portable example generator](make_example.py): optional Python, NumPy and Matplotlib; no report data or network access required.

Use the current task's storage location. Do not assume any drive letter, home directory, credentials or network service.
