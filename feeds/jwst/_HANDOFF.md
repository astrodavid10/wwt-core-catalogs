
### 2026-12-19 — 1 new image (NGC 602, MIRI)

- Refresh: 303 candidates; `find_new.py` → 3 new, all the December Picture of the Month
  (NGC 602 in the Small Magellanic Cloud, first released as `weic2425`): `potm2612a`
  (MIRI, 2,016 × 1,323 px), `potm2612b` (NIRCam crop) and `potm2612c` (MIRI crop), all at
  0.111″/px.
- `potm2612c` is a crop of `potm2612a` at the same scale → `rejects/`. `potm2612b` is
  covered by the existing NIRCam + MIRI composite `weic2425a` (8.5′ at 0.031″/px), which is
  wider and sharper → `on-hold/`.
- `potm2612a` is the only MIRI-only view of NGC 602, so it's kept. It's renamed from ESA's
  "Bringing hidden stars to light" to "NGC 602 (MIRI image)" to match its siblings.
  BandPass IR.
- Ingested on branch `jwst-update-2026-12b` (on top of `jwst-update-2026-12`) → emitted
  `jwst.wtml` 294 places. Upload `processed/potm2612a/` → `feeds/jwst/potm2612a/`.
ndle=jwst`, prepended to
  `catfiles/jwst.yml`; bands IR via `bandpass/apply_bands_to.py`) → emitted `jwst.wtml`
  293 places. Upload `processed/potm2611a/` and `processed/weic2624a/` → `feeds/jwst/<id>/`.
