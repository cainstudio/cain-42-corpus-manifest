# CAIN-42 — corpus manifest

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

A single machine-readable manifest of **634 OMEGA-ALLOWED sealed bundles**: bundle name, seal number, sealed timestamp, verdict and Merkle root. The SHA-256 of the manifest is committed beside it.

```bash
python3 verify_manifest.py
```

Use it to answer two questions without trusting a page: *is this bundle in the corpus?* and *which root does its seal cover?* If a bundle is absent, it is not claimed.

This manifest is generated from the public seal index; it does not add a signature of its own. The seals it lists are the signed objects.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**
