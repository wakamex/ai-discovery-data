# X thread source

Retrieved on 2026-08-16 from the structured FxTwitter response for each post.
The URL supplied for review points to the last post, not the thread root. The
maintained thread helper therefore returned only that post. The chain below was
reconstructed by following each response's `replying_to_status` field backward
to a post with no parent, then reversing the result. All six posts name the same
author, and every child points to the preceding post ID.

- Author: Tom Cunningham, `@testingham`
- Root: <https://x.com/testingham/status/2087323635958817214>
- Supplied terminal URL: <https://x.com/testingham/status/2087324838721667219>
- Publication span: 2026-08-11 23:41:50 to 23:46:36 UTC
- Structured endpoint pattern: `https://api.fxtwitter.com/i/status/{post_id}`
- Repository commit present eleven seconds before the terminal post:
  `02b40ed9c804fa7351008aa27413114d66ec8d02`
- Commit which originally added the five algorithm charts:
  `817531d5760b3d1868f8d442e11415a853880a59`

## Posts in source order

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

Media:

- X media ID: `2087323206558576640`
- Original URL: <https://pbs.twimg.com/media/HPepZbJacAAWnya.jpg?name=orig>
- Dimensions: 1574 by 1012 pixels
- Retrieved JPEG SHA-256:
  `8a7ea6f7f3a293d403ae0bbbc67c303a882d3b88662f470a25d548e7ca8f4797`
- Corresponding repository chart:
  [`problems/algorithms-cifar10/discovery-algorithms-cifar10.png`](../../../problems/algorithms-cifar10/discovery-algorithms-cifar10.png)

### 3. nanoGPT

- Post ID: `2087323639704437241`
- Published: 2026-08-11 23:41:50 UTC
- Parent: `2087323637485584605`
- Canonical URL: <https://x.com/testingham/status/2087323639704437241>

> NanoGPT: AI contributions, but no obvious trend-change.

Media:

- X media ID: `2087323580438876160`
- Original URL: <https://pbs.twimg.com/media/HPepvL9bEAAYVxl.jpg?name=orig>
- Dimensions: 1596 by 1010 pixels
- Retrieved JPEG SHA-256:
  `05edac087f49c36ded8a573ccdf43b31c6b36e77ddb74a291f2d6836e41b4934`
- Corresponding repository chart:
  [`problems/algorithms-nanogpt/discovery-algorithms-nanogpt.png`](../../../problems/algorithms-nanogpt/discovery-algorithms-nanogpt.png)

### 4. Stockfish

- Post ID: `2087323770600255903`
- Published: 2026-08-11 23:42:22 UTC
- Parent: `2087323639704437241`
- Canonical URL: <https://x.com/testingham/status/2087323770600255903>

> Stockfish: no obvious trend change:

Media:

- X media ID: `2087323761590837248`
- Original URL: <https://pbs.twimg.com/media/HPep5uzaoAA5Drt.jpg?name=orig>
- Dimensions: 1616 by 1026 pixels
- Retrieved JPEG SHA-256:
  `1d4dc37fb5c717b22b38c9577b1586d58bbde950fcb567e7bf69a28c5c36127b`
- Corresponding repository chart:
  [`problems/algorithms-stockfish/discovery-algorithms-stockfish.png`](../../../problems/algorithms-stockfish/discovery-algorithms-stockfish.png)

### 5. Compression and mixed-integer programming

- Post ID: `2087323944823189772`
- Published: 2026-08-11 23:43:03 UTC
- Parent: `2087323770600255903`
- Canonical URL: <https://x.com/testingham/status/2087323944823189772>

> More sparse ones: compression and mixed integer programming.

Compression media:

- X media ID: `2087323870764421121`
- Original URL: <https://pbs.twimg.com/media/HPeqAFgbUAETO29.jpg?name=orig>
- Dimensions: 1696 by 1046 pixels
- Retrieved JPEG SHA-256:
  `3621ee6e092923b79c1775252b6a85563e154a0524f1839fceaef2670785f57c`
- Corresponding repository chart:
  [`problems/algorithms-enwik9/discovery-algorithms-enwik9.png`](../../../problems/algorithms-enwik9/discovery-algorithms-enwik9.png)

Mixed-integer-programming media:

- X media ID: `2087323903123468288`
- Original URL: <https://pbs.twimg.com/media/HPeqB-DbMAAapyc.jpg?name=orig>
- Dimensions: 1660 by 1036 pixels
- Retrieved JPEG SHA-256:
  `572c70fe2274df228f0f974a20681b400a8a1efa1a590dc9aae238eff367bf84`
- Corresponding repository chart:
  [`problems/algorithms-gurobi/discovery-algorithms-gurobi.png`](../../../problems/algorithms-gurobi/discovery-algorithms-gurobi.png)

### 6. Repository link

- Post ID: `2087324838721667219`
- Published: 2026-08-11 23:46:36 UTC
- Parent: `2087323944823189772`
- Canonical URL: <https://x.com/testingham/status/2087324838721667219>

> My vibeslop analysis -- very happy to get constructive criticism:
> <https://github.com/tecunningham/ai-discovery-data/tree/main>

## Completeness boundary

This file preserves the complete ancestor chain ending at the supplied URL.
The additional direct public reply requested for the review is preserved in
[`X-REPLY.md`](X-REPLY.md). Completeness beyond that focal reply timeline is
not claimed.
