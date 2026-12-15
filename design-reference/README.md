# Evolved Floors design reference V1.0.0

This folder is a static design reference for the WordPress.com staging rebuild. It is not a site to publish, and it is not the production theme.

Open it from this folder with any static server:

```
python3 -m http.server 8765
```

Then visit the homepage, `/commercial-projects/`, `/commercial-flooring/` and `/projects/gold-coast-office/`.

Pages carry `noindex, nofollow`. `robots.txt` disallows all crawlers. Canonicals point at the proposed evolvedfloors.com.au URLs. The Gold Coast office case study URL is new and is not live yet.

The tender form is a simulation. Nothing is stored or sent. Reviewer checks on the form can force an upload failure, a dropped connection, or a slow connection.

The wordmark in the header is set in Inter because the live logo file includes an orange square, which this palette does not use. The source file is kept at `assets/source/logo-white.png`.
