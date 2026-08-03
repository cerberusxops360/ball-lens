# Provenance

Each manifest in this directory fixes one release commit; the accompanying
.ots file is its OpenTimestamps proof, anchored in the Bitcoin blockchain.

| Manifest | Fixes commit | Release | Bitcoin attestation |
|---|---|---|---|
| BALL-LENS-PROVENANCE-2026-08-02.txt | be35709 | v1.0.0 | see .ots |
| BALL-LENS-PROVENANCE-2026-08-03-rc1.txt | 33fce56 | v2.0.0-rc1 | block 960856 |

Verify a manifest yourself:

```
pip install opentimestamps-client
ots verify BALL-LENS-PROVENANCE-2026-08-03-rc1.txt.ots
```

This proves the manifest, and therefore the commit it names and every byte
of the repository at that commit, existed no later than the attesting
Bitcoin block. It is independent of GitHub and of the author.

Manifest files are never edited after stamping; editing one would break its
own proof. Attestation details are recorded here instead.
