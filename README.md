# Daily Brief

**Automation** · started 24 November 2026 · Python · scheduled agents

### A dozen newsletters, read for me by 6:45.

Reads a dozen newsletters and feeds every morning, compares what they agree on, and emails me an AI, tech, markets and science brief at 6:45, with a companion site.

## The problem

Following AI, tech, markets and science means a dozen newsletters a day, and most of them carry the same stories.

## Screenshots

![The main column of the Daily Brief website's Today page: an issue number and date, a headline about the Claude trust debate and Google moving agents onto MCP, a row of topic tags, a short summary and the start of the first story.](screenshots/01-today-page.webp)
*The companion site's Today page, Sunday 29 November (main column)*

## What it does

- **Ranks by agreement.** Stories that several sources carry rise to the top. Duplicates merge into one item with every link.
- **Says why it matters.** Each story gets a short note on why it matters, so I can read the issue in a few minutes.
- **A site that remembers.** An archive, story threads that follow a topic across days, watchboards, a markets table and a weekly review.
- **A sister digest.** Every Monday a second run scores new internships against my profile.

## How it works

**Collect** (~12 sources) → **Merge** (duplicates) → **Rank** (by agreement) → **Send** (email at 6:45)

## Under the hood

Each morning a scheduled agent collects a hundred or so stories from about twelve sources, merges duplicates, ranks what several sources agree on, and writes a short issue with why each story matters. It also covers new tools for my agent setup and the stocks I follow.

A companion site keeps the archive, story threads that follow a topic across days, watchboards, a markets table and a weekly review. A sister digest scores new internships against my profile every Monday.

## By the numbers

| | |
|---|---|
| **6:45** | every morning |
| **~12** | newsletters and feeds |
| **116** | stories read on 29 Nov |
| **7** | issues by 29 Nov |

## In this repository

- [sample-issue-2026-12-02.md](sample-issue-2026-12-02.md): one real issue, with the personal sections (my portfolio, my agent-kit radar) removed.
- [code/collect.py](code/collect.py): the standard-library collector that reads the feeds, follows the stories each newsletter links to and ranks what several sources agree on.

## About this repository

This is a public showcase. The source code lives in a private repository; this repo shows what the project delivers: screenshots, sample outputs and release notes.

More on the project: [https://portfolio.mat2s.com/projects/daily-brief/](https://portfolio.mat2s.com/projects/daily-brief/)

Built by Mat ([GitHub](https://github.com/mat-1-0)). All rights reserved unless a LICENSE file says otherwise.
