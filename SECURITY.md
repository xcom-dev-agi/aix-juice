# Security

## Reporting

Report vulnerabilities or integrity concerns to **info@xcom.dev** (PGP-encrypted
preferred).

## Verifying our evidence artifacts

All signed evidence packs in this repository (and on
[xcom.dev](https://xcom.dev)) are signed with the **XCOM Estate Signing** key.

- Public key & live fingerprint: **https://xcom.dev/signing-keys.html**
- Fingerprint: `CB5654C4F51314F5A14B7F95E20728559F5F23C6` (cross-check the
  `gpg --fingerprint CB5654C4` output against that page before trusting a
  signature)

```sh
gpg --import PUBLIC-SIGNING-KEY.asc
gpg --verify SHA256SUMS.sig SHA256SUMS
sha256sum -c SHA256SUMS
```

The CI badge in this repository runs the same verification on every push.

## Scope

This repository contains released evidence packs and evaluation protocols.
Production infrastructure, model-routing internals and internal tooling are not
part of any public repository — reports concerning those are accepted at the
same address.
