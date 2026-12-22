# Kotomimi website

The site at <https://kotomimi.davidstosik.me/>: a home page, a help page and a privacy
policy for the Kotomimi iPhone app, in English, French and Japanese. It is static, with no
JavaScript, cookies or analytics.

## Edit it

1. Change the text in `build.py`, or the look in `static/style.css`.
2. Build and preview at <http://localhost:8000>. This needs only Python 3:

   ```sh
   python3 build.py && python3 -m http.server -d _site
   ```

3. Push to `main`. GitHub Actions builds the site, checks its links and publishes it.

`build.py` starts with the settings: the contact address, the App Store link and the date
shown on the privacy policy.

**On release day**, set `APP_STORE`. Until then the home pages say "Coming soon".

## Rules

- **Never change the addresses of `help/` and `privacy/`** under `/`, `/fr/` and `/ja/`.
  Every released version of the app links to them.
- Make every change in all three languages.
- When the privacy policy changes, update `UPDATED`.
- This repository is public. Keep private details out of it, including email addresses
  other than the contact address.

## Replace the phone pictures

They are cut out of the App Store screenshots, which are made in the app's own repository.
With ImageMagick installed:

```sh
bash pictures.sh path/to/screenshots
```

## Hosting

GitHub Pages, with **GitHub Actions** as its source. The custom domain is set in the
repository's Pages settings. In DNS, `kotomimi` is a `CNAME` to `davidstosik.github.io`.

## Rights

The fonts are under the SIL Open Font License; see `static/fonts`. Everything else is
© 2026 David Stosik, all rights reserved.
