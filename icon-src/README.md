# Lucent icon generator

Pure-vector generator for both Lucent icon sets:

- `../icons/lucent/*.svg` — colorful frosted-glass squircles
- `../icons/lucent-glass/*.svg.tpl` — theme-adaptive templates that Omarchy recolors from the active theme

| File | Purpose |
| --- | --- |
| `glass_core.py` | Squircle canvas, glass gradients, specular rims, palette tokens |
| `motifs_a.py`, `motifs_b.py` | The drawn motifs (`m_*` functions) |
| `catalog.py` | Maps every icon name to a motif, a palette and optionally a dock builder |
| `vendor/dock_builders.py` | The hand-finished dock icon builders reused for a few names |
| `build_all.py` | Builds both sets |

Only Python 3's standard library is required.

## Rebuild

```bash
python3 icon-src/build_all.py            # writes ../icons/lucent and ../icons/lucent-glass
python3 icon-src/build_all.py --check    # rebuilds in a temp dir and compares with ../icons
python3 icon-src/build_all.py --render-test   # also renders lucent-glass with omarchy-theme-set-templates
```

`lucent-settings` is hand-finished and copied from the shipped sets unchanged.

## Add a new Omarchy icon

1. Find the new name: `scripts/check-upstream.sh` lists official icons missing from Lucent.
2. Pick an existing motif (see the `m_*` functions) or add a new `m_*` function in `motifs_a.py` or `motifs_b.py`.
3. Add one line to `CATALOG` in `catalog.py`:

```python
"new-app-name": ("m_existing_motif", "sky", None),
```

4. Rebuild and check: `python3 icon-src/build_all.py && python3 icon-src/build_all.py --check`
5. Refresh the previews if you like, then open a pull request with the new SVG and template.
