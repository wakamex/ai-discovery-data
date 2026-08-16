# X thread source

Retrieved on 2026-08-16 from the structured FxTwitter response for each post.
The URL supplied for review points to the focal terminal post in the recovered
ancestor chain, not the thread root. The
maintained thread helper therefore returned only that post. The chain below was
reconstructed by following each response's `replying_to_status` field backward
to a post with no parent, then reversing the result. All six posts name the same
author, and every child points to the preceding post ID.

- Author: tom cunningham, `@testingham`, X author ID `22747327`
- Root: <https://x.com/testingham/status/2087323635958817214>
- Supplied terminal URL: <https://x.com/testingham/status/2087324838721667219>
- Publication span: 2026-08-11 23:41:50 to 23:46:36 UTC
- Structured endpoint pattern: `https://api.fxtwitter.com/i/status/{post_id}`
- Inferred thread-time `main` head from the local DAG and later merge timing;
  no remote ref-event snapshot is preserved:
  `9faae10a38f9ae69f7a591e5d26965c5ca2d4cc9`
- Branch commit committer-timestamped eleven seconds before the terminal post,
  but merged into `main` about 38 minutes later:
  `02b40ed9c804fa7351008aa27413114d66ec8d02`
- Commit which originally added the five algorithm charts:
  `f8bfc68b4dbba2195c10a2008bd40c2c9c664834`

## Posts in source order

The blockquotes below are display-normalized text. X's raw text appends a
`t.co` entity to posts carrying media and uses a `t.co` entity for the final
GitHub link. Those raw trailing entities are recorded below each affected
post.

The exact posted JPEGs are identified by their X URLs and hashes below but are
not duplicated in this review folder. Their corresponding thread-time PNGs are
still recoverable from the local Git object database at the inferred `main`
snapshot. The current worktree PNGs are not substitutes because four were
regenerated later. A thread-time chart can be recovered without network access:

```sh
git show '9faae10:problems/algorithms-cifar10/discovery-algorithms-cifar10.png' \
  > /tmp/thread-cifar10.png
```

### 1. Claim

- Post ID: `2087323635958817214`
- Published: 2026-08-11 23:41:50 UTC
- Parent: none
- Canonical URL: <https://x.com/testingham/status/2087323635958817214>

> We've had 6 months of workable autoresearch but we \*don't\* seem to be
> seeing a notable acceleration in progress in algorithmic efficiency, at
> least in public leaderboards.
>
> Examples in thread.  Would be curious if there are good examples I'm
> missing.

### 2. CIFAR-10

- Post ID: `2087323637485584605`
- Published: 2026-08-11 23:41:50 UTC
- Parent: `2087323635958817214`
- Canonical URL: <https://x.com/testingham/status/2087323637485584605>

> There have been AI-driven contributions to CIFAR-10 , but not clear
> accelerations relative to the historical trend.

Raw trailing entity: `https://t.co/PpXB1kJkh7`

Media:

- X media ID: `2087323206558576640`
- Original URL: <https://pbs.twimg.com/media/HPepZbJacAAWnya.jpg?name=orig>
- Dimensions: 1574 by 1012 pixels
- Retrieved JPEG SHA-256:
  `8a7ea6f7f3a293d403ae0bbbc67c303a882d3b88662f470a25d548e7ca8f4797`
- Thread-time local Git object:
  `9faae10:problems/algorithms-cifar10/discovery-algorithms-cifar10.png`
- Thread-time PNG SHA-256:
  `a51c0716ae6047406b15d25a40d05f59918278696af21d4e8b906d1d3c966f46`
- Visual content: log-scale A100 seconds to 94 percent accuracy, with AI-labeled
  late records and January 2026 onward shaded.

### 3. nanoGPT

- Post ID: `2087323639704437241`
- Published: 2026-08-11 23:41:50 UTC
- Parent: `2087323637485584605`
- Canonical URL: <https://x.com/testingham/status/2087323639704437241>

> NanoGPT: AI contributions, but no obvious trend-change.

Raw trailing entity: `https://t.co/FQqwh2oBzR`

Media:

- X media ID: `2087323580438876160`
- Original URL: <https://pbs.twimg.com/media/HPepvL9bEAAYVxl.jpg?name=orig>
- Dimensions: 1596 by 1010 pixels
- Retrieved JPEG SHA-256:
  `05edac087f49c36ded8a573ccdf43b31c6b36e77ddb74a291f2d6836e41b4934`
- Thread-time local Git object:
  `9faae10:problems/algorithms-nanogpt/discovery-algorithms-nanogpt.png`
- Thread-time PNG SHA-256:
  `164b057f9397be4cdedb34f4428276f042f973d964a93c4e7e81fba2dad472ea`
- Visual content: log-scale minutes to the fixed validation-loss target, with
  AI-labeled records and January 2026 onward shaded.

### 4. Stockfish

- Post ID: `2087323770600255903`
- Published: 2026-08-11 23:42:22 UTC
- Parent: `2087323639704437241`
- Canonical URL: <https://x.com/testingham/status/2087323770600255903>

> Stockfish: no obvious trend change:

Raw trailing entity: `https://t.co/iyeTuVebkU`

Media:

- X media ID: `2087323761590837248`
- Original URL: <https://pbs.twimg.com/media/HPep5uzaoAA5Drt.jpg?name=orig>
- Dimensions: 1616 by 1026 pixels
- Retrieved JPEG SHA-256:
  `1d4dc37fb5c717b22b38c9577b1586d58bbde950fcb567e7bf69a28c5c36127b`
- Thread-time local Git object:
  `9faae10:problems/algorithms-stockfish/discovery-algorithms-stockfish.png`
- Thread-time PNG SHA-256:
  `b38f9f6abe1e1d977b99fd17ab853023cebe8227e4f9c5e216d5706408c34f66`
- Visual content: development-build Elo against Stockfish 15 from 2013, release
  markers, an open LLM-date marker, and January 2026 onward shaded.

### 5. Compression and mixed-integer programming

- Post ID: `2087323944823189772`
- Published: 2026-08-11 23:43:03 UTC
- Parent: `2087323770600255903`
- Canonical URL: <https://x.com/testingham/status/2087323944823189772>

> More sparse ones: compression and mixed integer programming.

Raw trailing entity: `https://t.co/asQKFbD3uj`

Compression media:

- X media ID: `2087323870764421121`
- Original URL: <https://pbs.twimg.com/media/HPeqAFgbUAETO29.jpg?name=orig>
- Dimensions: 1696 by 1046 pixels
- Retrieved JPEG SHA-256:
  `3621ee6e092923b79c1775252b6a85563e154a0524f1839fceaef2670785f57c`
- Thread-time local Git object:
  `9faae10:problems/algorithms-enwik9/discovery-algorithms-enwik9.png`
- Thread-time PNG SHA-256:
  `941084e7fc01634683f3a19010a7450162cce6b90622533a26c84a4333f724ab`
- Visual content: Hutter and Large Text Compression Benchmark byte frontiers,
  an open pending cmix-lex point, and January 2026 onward shaded.

Mixed-integer-programming media:

- X media ID: `2087323903123468288`
- Original URL: <https://pbs.twimg.com/media/HPeqB-DbMAAapyc.jpg?name=orig>
- Dimensions: 1660 by 1036 pixels
- Retrieved JPEG SHA-256:
  `572c70fe2274df228f0f974a20681b400a8a1efa1a590dc9aae238eff367bf84`
- Thread-time local Git object:
  `9faae10:problems/algorithms-gurobi/discovery-algorithms-gurobi.png`
- Thread-time PNG SHA-256:
  `c6cb3ecd47293321e915b79107db9f01f95bc035763b692977ed622e405cdce6`
- Visual content: chained MIP speedup from Gurobi 9.5 through 13, with the
  January 2026 region shaded and the last release carried forward.

### 6. Repository link

- Post ID: `2087324838721667219`
- Published: 2026-08-11 23:46:36 UTC
- Parent: `2087323944823189772`
- Canonical URL: <https://x.com/testingham/status/2087324838721667219>

> My vibeslop analysis -- very happy to get constructive criticism:
> <https://github.com/tecunningham/ai-discovery-data/tree/main>

Raw source text ends with `https://t.co/oaUPhLLBjT`, which resolves to the
displayed GitHub URL.

## Completeness boundary

This file preserves the complete ancestor chain ending at the supplied URL.
The additional direct public reply requested for the review is preserved in
[`X-REPLY.md`](X-REPLY.md). Completeness beyond that focal reply timeline is
not claimed.
