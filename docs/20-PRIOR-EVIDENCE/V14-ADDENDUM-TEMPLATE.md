
# V14 ADDENDUM TEMPLATE (machine-readable lineage — adopt for every future pack)

**To be instantiated by the next pack build. Contract, per MD-XLIII followthrough:**

```yaml
lineage:
  parent_sha16: "<previous pack sha16>"        # machine-greppable; export gate asserts parent still valid in-archive
  this_sha16: "<this pack sha16>"              # set by the export chain after PASS
  pack: "V<N>"
  delta_count: <N files>                       # must match manifest arithmetic
  measured_stamp_utc: "<date -u %Y-%m-%dT%H:%MZ at addendum write>"
  gates: ["labelcheck","receipts(remote-checked)","contamination","adjudication","provenance-pin","saa-syntax","saa-canonical-sha","saa-zero-leak","saa-semantics","saa-registry","archive"]
```

**Kit growth tracker rule:** every kit refresh updates `KIT-MANIFEST.md`
(first-pack-version per file) BEFORE the tar; the addendum references the
manifest's row count.

**Oracle-enforcement evidence rule:** every pack whose delta touches
`commit-prereg.sh`, oracle docs, or probes must include the refusal-transcript
set (currently 3; add one per new refusal class).
