# Common Ground

Source for <https://wkthompson.com/>, built with [MyST](https://mystmd.org). Pushing to `main` deploys it.

The site has two kinds of writing:

- **Blog** (`posts/`): written by Will, with AI used only for fact checking, spell checking and advice.
- **Explainers** (`explainers/`): written by Will, by AI, or by both. Each names its author.

## Add a blog post

Create `posts/my-post.md`:

```markdown
---
title: My post
date: 2027-01-15
description: One line shown on the blog page.
---
```

The Blog page lists it automatically, newest first, and it joins the RSS feed at `/feed.xml`.

## Add an explainer

1. Create `explainers/<chapter>/<name>.md`. Name the author in the frontmatter if it is not Will, for example `authors: Claude (Anthropic)`.
2. List it in `myst.yml` under its chapter, and add a card to `explainers/<chapter>.md`.
3. Put any standalone HTML page in `static/explainers/<name>/index.html` and link to it. Don't reuse a chapter name for `<name>`.
