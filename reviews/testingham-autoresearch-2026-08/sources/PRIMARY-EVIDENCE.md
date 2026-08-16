# Primary evidence checks

Retrieved or rechecked on 2026-08-16 unless otherwise stated. This note keeps
the exact URLs, relevant fields, and response hashes needed to audit the source
corrections. It does not replace the complete upstream works.

## X thread and reply

The complete reconstructed six-post ancestor chain is preserved in
[X-THREAD.md](X-THREAD.md). The one direct public reply visible under the
supplied terminal post is preserved in [X-REPLY.md](X-REPLY.md), with normalized
logged-out timeline provenance in
[X-REPLY-TIMELINE.json](X-REPLY-TIMELINE.json).

Each post was checked through the structured endpoint pattern:

```text
https://api.fxtwitter.com/i/status/{post_id}
```

The local files preserve post IDs, author IDs, timestamps, parent relations,
display-normalized text, raw trailing `t.co` entities, media URLs, dimensions,
and retrieved media hashes. Completeness limits are stated in those files.

## Gurobi v13

Primary archived source:

<https://web.archive.org/web/20251127034427id_/https://www.gurobi.com/whats-new-gurobi-13-0/>

Decoded HTML SHA-256:

```text
737484bf4753f39c435cb947837f05b3b51e38141bb5bae807b533066e2e3afa
```

Raw archived response SHA-256 when retrieved without transfer decoding:

```text
8dbb70d299349483a8af1ebab7f4f312f7ba2b4657af7015768bf77b57f61a28
```

Relevant official table:

| Algorithm | Overall, models over 1 second | Hard models over 100 seconds |
|---|---:|---:|
| LP | 0.6 percent | 3.9 percent |
| MIP | 8.2 percent | 15.9 percent |
| MIQP | 5.1 percent | 7.3 percent |
| MIQCP | 13.2 percent | 25.8 percent |

This directly falsifies the repository statement that MIP is 0.6 percent
overall and 8.2 percent on hard models.

The local history identifies the edit that introduced the error:

```text
commit 8ddadd244a8136d7645e1cc7517a31583ce7f781
message: Correct Gurobi v13 bracket and matrix provenance
```

That commit changed the v13 CSV factor from 1.082 to 1.006. The prior value is
consistent with the official MIP row.

Compact reproduction:

```sh
audit_dir=$(mktemp -d)
archive='https://web.archive.org/web/20251127034427id_/https://www.gurobi.com/whats-new-gurobi-13-0/'
curl -LfsS -A 'Mozilla/5.0' "$archive" -o "$audit_dir/gurobi-v13.raw"
sha256sum "$audit_dir/gurobi-v13.raw"
gzip -dc "$audit_dir/gurobi-v13.raw" > "$audit_dir/gurobi-v13.html"
sha256sum "$audit_dir/gurobi-v13.html"
sed 's/></>\n</g' "$audit_dir/gurobi-v13.html" | rg -n -A45 -B3 'ALGORITHM'
```

The audit directly rechecked v13. The v10 and v11 live row URLs return 404 and
v12 redirects, so the earlier three local factors are inputs to the cumulative
sensitivity rather than newly source-verified values. A repository repair
should vendor archived evidence for all four rows.

## cmix-lex author-reported pending package

Primary author repository:

<https://github.com/blahem/cmix-lex/blob/main/README.md>

Commit-pinned raw source:

<https://raw.githubusercontent.com/blahem/cmix-lex/370e698f7ea62168cc64326ff97950c3dc212691/README.md>

Retrieved raw README SHA-256:

```text
c15405ff1889ba5297bfe42f791cec43a35464922b3e6963bd0665d26b78bfde
```

The author's result table states:

```text
previous record L             110,793,128 bytes
archive9                      109,190,109 bytes
cmix                              459,938 bytes
total S                       109,650,047 bytes
improvement                       1.0317 percent
maximum qualifying integer total      109,685,196 bytes
margin below that maximum                   35,149 bytes
```

The repository CSV takes only the archive value. Hutter scoring adds the
compressor, so the derived audit carries 109,650,047 as the author-stage
sensitivity. The pending status remains unchanged.

Compact reproduction:

```sh
curl -fsSL 'https://raw.githubusercontent.com/blahem/cmix-lex/370e698f7ea62168cc64326ff97950c3dc212691/README.md' \
  | nl -ba | sed -n '31,42p'
```

## cmix-lex committee judging stage

Official Hutter Prize discussion:

<https://groups.google.com/g/Hutter-Prize/c/HTCx_bC9C5M>

The June 27, 2026 judging post begins a 30-day comment and verification period
for a committee-compiled and tested build. Its stage-specific values are:

```text
compressor                470,599 bytes
archive               109,201,040 bytes
committee total       109,671,639 bytes
improvement              1.012237 percent
```

This differs from the author's June 26 package, whose executable and archive
sum to 109,650,047. Both clear the one-percent threshold, but neither was an
awarded frontier at the review date. The judging post initially describes
shared credit with Kaido Orav, then documents an allocation dispute and says
the final split would be decided after the comment period. The defensible label
is provisional, disputed shared credit, not settled sole credit for either
party.

Google Groups responses contain dynamic content, so a raw response hash is not
stable. This note preserves the normalized stage fields locally. A compact
source check is:

```sh
audit_dir=$(mktemp -d)
curl -fsSL -A 'Mozilla/5.0' \
  'https://groups.google.com/g/Hutter-Prize/c/HTCx_bC9C5M' \
  -o "$audit_dir/cmix-lex-judging.html"
rg -o 'Jun 27, 2026|S = 470,599 \+ 109,201,040|S = 109,671,639|50-50 split' \
  "$audit_dir/cmix-lex-judging.html"
```

## Hutter prize status and rules

Primary prize pages:

- <http://prize.hutter1.net/>
- <http://prize.hutter1.net/hrules.htm>

Retrieved root-page SHA-256:

```text
065186dc3e6ef61f295aa30873c142bd6e4a2f6f310cfbd1d28ec09cbc6cbff7
```

Retrieved rules-page SHA-256:

```text
e55d9f96b227e61ec0996adaf36304185d74db8c17093b403bb325240b2dc163
```

The root table still lists fx2-cmix at 110,793,128 as the eighth winner and
shows the next qualifying total below 109,685,197. The rules define score `S`
to include the program plus archive and require a minimum award of one percent
of the prize fund. Current resource rules use `70,000 / T` hours. The source
retains a `50,000 / T` formula inside an HTML comment. That suggests the page
text changed, but the comment alone does not date an effective rule change.

Compact reproduction:

```sh
audit_dir=$(mktemp -d)
curl -fsSL -A 'Mozilla/5.0' 'http://prize.hutter1.net/' \
  -o "$audit_dir/hutter.html"
curl -fsSL -A 'Mozilla/5.0' 'http://prize.hutter1.net/hrules.htm' \
  -o "$audit_dir/hrules.html"
sha256sum "$audit_dir/hutter.html" "$audit_dir/hrules.html"
rg -n -A8 -B5 "110'793'128|109'685'197" "$audit_dir/hutter.html"
rg -n -A14 -B5 "70'000|50'000|Minimum award" "$audit_dir/hrules.html"
```

## Large Text Compression Benchmark

Primary pages:

- <http://mattmahoney.net/dc/text.html>
- <http://mattmahoney.net/dc/textrules.html>

Retrieved SHA-256 values:

```text
text.html       05fa3309eef8a562c76325cb00dee8e1f3938255acf3c64eb2c78adbb026eee4
textrules.html  298726ab404f5c9ec4d10409080e1000215049acfce33ea4b4c08ca3f471a552
```

The current table lists cmix v18, released 2019-08-02, at 115,923,328 total
bytes. The local chronology omits it. It also prints nncp v2 with archive
114,317,255, decompressor 99,671, and total 114,317,255. The printed total is
internally inconsistent; adding the components gives 114,416,926. The local
CSV deliberately copied the printed total, so the audit treats the earlier
level as suspect rather than silently repairing the source.

Compact reproduction:

```sh
audit_dir=$(mktemp -d)
curl -fsSL -A 'Mozilla/5.0' 'http://mattmahoney.net/dc/text.html' \
  -o "$audit_dir/text.html"
curl -fsSL -A 'Mozilla/5.0' 'http://mattmahoney.net/dc/textrules.html' \
  -o "$audit_dir/textrules.html"
sha256sum "$audit_dir/text.html" "$audit_dir/textrules.html"
rg -n -A3 -B3 'cmix v18|nncp v2 ' "$audit_dir/text.html"
```

## Local interactive compression rendering

The repository's static compression figure and prose treat cmix-lex as pending.
The interactive builder at `tools/build_docs.py` omits the CSV's `award` field
from its values, then applies one solid step line and one filled point layer to
all rows. The generated `docs/algorithms-enwik9.html` therefore joins and fills
the pending point.

Compact local check:

```sh
python3 - <<'PY'
import json
from pathlib import Path

text = Path("docs/algorithms-enwik9.html").read_text(encoding="utf-8")
prefix = "vegaEmbed('#chart0', "
start = text.index(prefix) + len(prefix)
end = text.index(", {actions:", start)
spec = json.loads(text[start:end])
pending = next(row for row in spec["data"]["values"]
               if row["program"] == "cmix-lex")
print(pending)
print([layer["mark"] for layer in spec["layer"]])
PY
```

## fx2-cmix model assistance

Primary author repository:

<https://github.com/kaitz/fx2-cmix/blob/main/README.md>

Commit-pinned raw source:

<https://raw.githubusercontent.com/kaitz/fx2-cmix/04c5806f99b9b0fa8572be8c8063b4324ec405de/README.md>

Retrieved raw README SHA-256:

```text
d5459e04dca6a07283d32b0be6ec0bae0c9041a9e152c01396b3c8f0d3b490a3
```

The article-order section says that each Wikipedia article receives a
1,024-dimensional embedding from voyage-large-2-instruct. The pipeline then
uses t-SNE, k-means, sorting, reversal, and manual sorting. The same README
reports:

```text
compressor executable      441,463 bytes
self-extracting archive 110,351,665 bytes
total                  110,793,128 bytes
```

This establishes model assistance but not AI authorship or autonomy.

Compact reproduction:

```sh
curl -fsSL 'https://raw.githubusercontent.com/kaitz/fx2-cmix/04c5806f99b9b0fa8572be8c8063b4324ec405de/README.md' \
  | nl -ba | sed -n '1,8p;55,62p;99,108p'
```

## starlit model-assisted search

Primary author repository:

<https://github.com/amargaritov/starlit/blob/master/README.md>

Commit-pinned raw source:

<https://raw.githubusercontent.com/amargaritov/starlit/14d68047e7b89f81c4504dc05f8e57a96247d880/README.md>

Retrieved raw README SHA-256:

```text
793d76ec951a3b7a92714f87b4aecf1718763e737addead20043142f4bfd189a
```

The algorithm description says articles are mapped to feature vectors with a
Doc2Vec model, then a traveling-salesman problem is solved to find an article
order. It also says the ordering-search phase is not constrained by the
submitted compressor's complexity limit because only the resulting order is
included.

This is machine-learning-assisted offline research. It predates current
generative agents and should not be conflated with autonomous authorship.

Compact reproduction:

```sh
curl -fsSL 'https://raw.githubusercontent.com/amargaritov/starlit/14d68047e7b89f81c4504dc05f8e57a96247d880/README.md' \
  | nl -ba | sed -n '47,56p'
```

## nanoGPT ledger and timing break

Commit-pinned upstream ledger:

<https://raw.githubusercontent.com/KellerJordan/modded-nanogpt/ecbb586296d3dac36fd206211f25d63bad4a6b35/README.md>

Retrieved README SHA-256:

```text
c2f570f473bd1e7d5bee5dc77d485084eaf714aac0822e89ead1e90fff9853fe
```

The local staleness probe parsed no record after vendored record 89. The local
ledger also preserves two source-documented re-timings of record 21: 2.997
minutes on 2025-02-01 after warmup and tuning-rule changes, then 3.014 minutes
on 2025-05-24 as the comparable baseline for record 22 onward. For that reason,
the audit labels the printed 3.570 to 1.894 full-2025 arithmetic as crossing a
measurement break.

Compact reproduction:

```sh
curl -fsSL 'https://raw.githubusercontent.com/KellerJordan/modded-nanogpt/ecbb586296d3dac36fd206211f25d63bad4a6b35/README.md' \
  | sha256sum
uv run --no-project python problems/algorithms-nanogpt/fetch.py
nl -ba problems/algorithms-nanogpt/nanogpt-records.csv | sed -n '19,27p'
```

## Stockfish and NextChessMove

Primary measurement page:

<https://nextchessmove.com/dev-builds>

Canonical extracted 2,582-row CSV SHA-256:

```text
a29a95e2867002d413769dbe39257d658d89f933d6c5e7d70497d0754437b7a4
```

The raw HTML is not a stable hash target because each response changes a CSRF
token. The canonical CSV extracts the longest `let data =` JSON array and fixes
the field order. The timestamp is the committer timestamp, not the test time.
The relevant rows are:

```text
f4bcd40409f94bd397a083c5d6243bac6dcc6d85
2026-07-20T09:06:41
Standard 139.14 plus or minus 1.94; Gamepair 331.77 plus or minus 6.95

db98633b1f8bbcad850bee892ec143ff8723ba80
2026-07-26T10:44:45
Avoid recomputing threat/pp accumulation for some king moves.
Standard 139.42 plus or minus 1.95; Gamepair 331.46 plus or minus 6.90

23cf5d827388e84d4389b40025ef401db4925f25
2026-07-26T10:52:43
Remove Unused Option Constructor
Standard 137.27 plus or minus 1.97; Gamepair 323.87 plus or minus 6.80
```

The middle row is the LLM-credited commit identified by the repository. The chart
selects `23cf5d...` because it is the last local row on that date. The earlier
`f4bcd...` row supports both comparisons: the credited build is a nominal new
Standard maximum by 0.28 Elo, but is below the prior Gamepair maximum.

The page also carries this configuration notice in substance: NCM had built
for the wrong BMI2 architecture on AMD EPYC servers, and builds from commit
`e17725f4` on 2026-04-26 target AVX2. The adjacent local CSV values move from
127.23 to 132.92 Elo across that boundary.

Official Stockfish commit:

<https://github.com/official-stockfish/Stockfish/commit/db98633b1f8bbcad850bee892ec143ff8723ba80>

Compact reproduction:

```sh
audit_dir=$(mktemp -d)
curl -fsSL -A 'Mozilla/5.0' 'https://nextchessmove.com/dev-builds' \
  -o "$audit_dir/ncm.html"
python3 - "$audit_dir/ncm.html" "$audit_dir/ncm.csv" <<'PY'
import csv
import json
import sys

text = open(sys.argv[1], encoding="utf-8").read()
arrays = []
for line in text.splitlines():
    if "let data = " not in line:
        continue
    try:
        arrays.append(json.loads(line.split("let data = ", 1)[1].strip().removesuffix(";")))
    except json.JSONDecodeError:
        pass
rows = max(arrays, key=len)
with open(sys.argv[2], "w", newline="", encoding="utf-8") as handle:
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(["hash", "committer_timestamp", "message", "release",
                     "standard_elo", "standard_err", "gamepair_elo", "gamepair_err"])
    for row_hash, timestamp, message, release, standard, gamepair in rows:
        writer.writerow([row_hash, timestamp, message, release or "",
                         *standard, *gamepair])
PY
sha256sum "$audit_dir/ncm.csv"
python3 - "$audit_dir/ncm.csv" <<'PY'
import csv
import sys

for row in csv.DictReader(open(sys.argv[1], encoding="utf-8")):
    if row["hash"].startswith(("f4bcd", "db98633", "23cf5d")):
        print(row)
PY
```

The live page had advanced beyond the local 2,542-row CSV at retrieval time.
The 25 additions and one removal affecting the matched audit window are
preserved in [STOCKFISH-LIVE-WINDOW-DELTA.csv](STOCKFISH-LIVE-WINDOW-DELTA.csv).
That file allows the live-window sensitivity to reproduce locally even after
the page advances. The full canonical hash remains a dated snapshot identifier.

## Local arithmetic outputs

The three stage-specific source-correction rows and their numerical effects are
in [source-corrections.csv](../derived/source-corrections.csv). The generator
asserts that the local repository still contains the audited incorrect values
before applying the explicit derived corrections.

```sh
uv run --no-project python reviews/testingham-autoresearch-2026-08/analyze.py --check
```
