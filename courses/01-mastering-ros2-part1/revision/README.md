# Revision materials

Editable Markdown is the source of truth. Regenerate PDFs after changing lessons, status or commands.

| Master notes | Generated PDF |
| --- | --- |
| [Complete revision guide](complete-revision-guide.md) | [Complete guide PDF](pdfs/ROS2_Part1_Complete_Revision_Guide.pdf) |
| [Commands cheat sheet](commands-cheatsheet.md) | [Commands PDF](pdfs/ROS2_Commands_Cheat_Sheet.pdf) |
| [Interview questions](interview-questions.md) | [Questions PDF](pdfs/ROS2_Interview_Questions.pdf) |
| [Practical index](practical-index.md) | [Index PDF](pdfs/ROS2_Part1_Practical_Index.pdf) |

Also see the short [quick reference](quick-reference.md). These notes are original explanations, not copied course material. Planned lessons are intentionally included for revision with explicit status labels.

## Rebuild

Use Python 3 with ReportLab installed; dependencies and font requirements are in [scripts](../../../scripts/README.md).

```bash
python3 scripts/build-revision-pdfs.py
```

This renderer supports the Markdown subset used in these four master notes: headings, paragraphs, fenced code, lists, links and pipe tables. It embeds DejaVu fonts when installed, uses readable page styles and page numbers, and maps relative links to the intended GitHub main paths. Those new remote paths will work after owner-approved publication. Run it from any directory; output paths are resolved relative to the script.

The complete guide consolidates the ten lesson snapshots; after editing a lesson, update the corresponding guide section before regenerating. The renderer never claims to synchronize prose automatically.

## Existing revision PDF check

A targeted filename search in local Downloads and Documents found a ROS 2 URDF/RRBot practical revision guide, but no matching Part 1 revision PDF. The URDF guide was left untouched and was not copied or republished: it covers another stage and its contents/rights have not been reviewed for this migration. If the earlier Part 1 guide is available, place an authorized copy here for review; do not overwrite it with generated files.
