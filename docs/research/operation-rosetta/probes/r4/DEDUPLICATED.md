Three captured outputs were byte-identical to files kept here and were removed
to save space: `ctx1.json` and `ctx2.json` (two consecutive context reads) were
identical to `before.json`; `ml2.json` was identical to `ml1.json`. That two
consecutive reads were identical is itself the observation the R4 report cites.

SHA-256 of the five files as captured, so the identity can still be checked
against the two files kept:

```
dc984e91f9865c0015f044d50d6d2dfaebb1bbb3add2d063b3e730d11ccbb697  ctx1.json
dc984e91f9865c0015f044d50d6d2dfaebb1bbb3add2d063b3e730d11ccbb697  ctx2.json
dc984e91f9865c0015f044d50d6d2dfaebb1bbb3add2d063b3e730d11ccbb697  before.json
9bbe4a6b22b653faa11b70e55a336c6b165dc37726ae587810d3a0326d4fbc5a  ml1.json
9bbe4a6b22b653faa11b70e55a336c6b165dc37726ae587810d3a0326d4fbc5a  ml2.json
```
