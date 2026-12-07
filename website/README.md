# website

Static site for this study, built with Vite and TypeScript. `public/data.json` is projected from validated results and claims.json by `build/project_data.py`; `build/check_projection.py` compares every shown value back to its source. `tools/check_export.py <export.json>` checks a downloaded width export against the built data.

```
npm ci
npm run build      # writes dist/
npm run check      # projection check
npm run preview    # 127.0.0.1 only
```

`SITE_BASE` sets the base path (default `./`). The page carries `noindex`.
