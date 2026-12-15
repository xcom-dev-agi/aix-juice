
# XCOM-EXTERNAL-SIGNATURE-BINDING-SPEC (Review XXXVI Art 03)

## Problem (verified)
The published pack authenticates: (a) per-file integrity via SHA256SUMS (28/28 verified), (b) INDEX provenance via `INDEX.md.sig` (GPG Good). **Not yet authenticated:** the manifest itself — an attacker able to exchange the whole pack (files + SHA256SUMS + INDEX.md + INDEX.md.sig together) presents self-consistent forged evidence. Art 03 correctly requires binding the manifest digest into a controller-authenticated signature.

## Binding chain (V1.2 spec; build = draft stage under Art 21/24)
```
pubkey.asc  ← distributed out-of-band (xcom.dev/signing-keys.html, fingerprint CB5654C4F51314F5A14B7F95E20728559F5F23C6)
SHA256SUMS  ← sha256sum of every payload file (excl. manifest + INDEX docs)
SHA256SUMS.sig  ← NEW: detached GPG signature OVER SHA256SUMS bytes   ← the binding
INDEX.md     ← cites: manifest-sha16 + "verify SHA256SUMS.sig first, then -c, then INDEX"
INDEX.md.sig ← detached signature over INDEX.md
```
**Verification order (reviewers):**
1. `gpg --import PUBLIC-SIGNING-KEY.asc`; fingerprint must equal the out-of-band page.
2. `gpg --verify SHA256SUMS.sig SHA256SUMS` ← binding check (NEW).
3. `sha256sum -c SHA256SUMS` ← payload integrity.
4. `gpg --verify INDEX.md.sig INDEX.md` ← index/pack metadata.

## Key-owner authentication (Art 02 outstanding item)
Independent authentication that the key-holder is XCOM (not just that signatures chain) requires an out-of-band controller act: publishing the SAME fingerprint through a second channel the controller controls (e.g. registrar-verified DNS TXT at xcom.dev: `"xcom-signing-fingerprint=CB5654C4F51314F5A14B7F95E20728559F5F23C6"`). Spec delivered; the DNS/publication act is controller-gated (Art 24: no permission expansion).

## Build note
`gpg --detach-sign SHA256SUMS` + INDEX mention = two mechanical steps on the next pack increment (v1.2). Published v1.1 REMAINS AS-IS under Art 21 (drafting only); the published artifact is not modified this wave.
