# Common Ground

Source for <https://schorndorfer.github.io/wkthompson/>, built with [MyST](https://mystmd.org). Pushing to `main` deploys it.

## Add a blog post

Create `posts/my-post.md`:

```markdown
---
title: My post
date: 2027-01-15
description: One line shown on the blog page.
---
```

The blog page lists it automatically, newest first, and it joins the RSS feed at `/feed.xml`. Put standalone HTML pages in `static/explainers/<name>/index.html` and link to them from a post.
