# Changelog

All notable changes to py-words for Android. The releases are on
[GitHub](https://github.com/nivaca/py-words-android/releases).

## 2.30 — 2027-01-01

- py-words 3.52, in place of 3.51 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).

## 2.29 — 2027-01-01

- py-words 3.51, in place of 3.50 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).

## 2.28 — 2026-12-31

- py-words 3.50, in place of 3.49 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).
- `tools/update-py-words.py` updates the F-Droid repository with a Python
  3.14 or later (the system's `python3`, or `python3.15`, `python3.14`):
  run by the release of py-words, under its Python 3.13, it gave
  "tools/update.py needs Python 3.14 or later" and left the repository as
  it was; new `tests/test_update.py`.

## 2.27 — 2026-12-28

- py-words 3.49, in place of 3.48 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).
- The notes that `tools/update-py-words.py` writes for a release give the
  new address of the F-Droid repository (those of 2.26 still had the old
  one on Codeberg, and were corrected by hand).

## 2.26 — 2026-12-28

- py-words 3.48, in place of 3.47 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).
- The F-Droid repository is now at `https://nicolasvaughan.org/fdroid/repo`,
  on GitHub Pages; the old address on Codeberg is no longer updated. Its key
  is the same, but it has to be added again in F-Droid.

## 2.25 — 2026-12-27

- **Zenodo:** the source of each release is deposited on Zenodo, with a
  DOI for each version under the concept DOI
  [10.5281/zenodo.25703075](https://doi.org/10.5281/zenodo.25703075);
  2.24 was the first. `tools/zenodo.py` and `tests/test_zenodo.py` (28
  tests) come from the other apps, and `.zenodo.json` holds the
  metadata. `tools/update-py-words.py` collects the deposit before it
  pushes anything and uploads it after the GitHub release, with
  `--zenodo-draft` and `--no-zenodo`; it checks for the token first.
- `SHA256SUMS` and its signature are made in `build/release/`, and the
  deposit in `build/zenodo/`; both are deleted after the release, so
  `dist/` keeps only the APK and its signature.
- The public key is now `GPG-KEY-py-words-android.asc`, the same key; until
  2.24 it was `py-words-signing-key.asc`.
- The fourth screenshot of the store and the READMEs shows the Settings
  dialog, in place of the menu of sources that 2.5 removed.
- Curly quotes (“ ”) instead of angle ones in the Spanish texts and in
  `tools/update-py-words.py`; the header of the changelogs points to the
  releases on GitHub only.

## 2.24 — 2026-12-27

- The cookie consent window of the university (Usercentrics) no longer
  appears in the app, on the phone or with the web page: the WebView
  answers its script (`*.usercentrics.eu`, `*.usercentrics.com`) with an
  empty file, in `shouldInterceptRequest`.
- The search box starts in lower case: the keyboard no longer puts a
  capital at the start of each search (Shift still gives one). After each
  page loads, the app sets `autocapitalize="none"` on its text fields.

## 2.23 — 2026-12-17

- py-words 3.47, in place of 3.46 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).

## 2.22 — 2026-12-17

- py-words 3.46, in place of 3.45 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).

## 2.21 — 2026-12-15

- py-words 3.45, in place of 3.44 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).

## 2.20 — 2026-12-15

- py-words 3.44, in place of 3.43 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).

## 2.19 — 2026-12-10

- py-words 3.43, in place of 3.42 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).

## 2.18 — 2026-12-10

- py-words 3.42, in place of 3.41 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).
- The release script (`tools/update-py-words.py`) makes the tag with
  nicolasvaughan@proton.me, the address of the signing key, as the
  tagger's, so that GitHub shows the tag as verified; the commits keep
  their own address.

## 2.17 — 2026-12-04

- py-words 3.41, in place of 3.40 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).
  The dictionary and its page are the same as in 3.40; only the number
  of the version changed.

## 2.16 — 2026-12-03

- py-words 3.40, in place of 3.39 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).
  The dictionary and its page are the same as in 3.39; only the number
  of the version changed.

## 2.15 — 2026-12-03

- py-words 3.39, in place of 3.38 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).

## 2.14 — 2026-12-02

- py-words 3.38, in place of 3.37 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).

## 2.13 — 2026-12-02

- py-words 3.37, in place of 3.36 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).

## 2.12 — 2026-12-02

- py-words 3.36, in place of 3.35 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).

## 2.11 — 2026-11-28

- py-words 3.35, in place of 3.34 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).

## 2.10 — 2026-11-28

- py-words 3.34, in place of 3.33 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).

## 2.9 — 2026-11-27

- py-words 3.33, in place of 3.32 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).

## 2.8 — 2026-11-26

- py-words 3.32, in place of 3.31 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).

## 2.7 — 2026-11-24

- py-words 3.31, in place of 3.30 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).
  The dictionary and its page are the same as in 3.30; only the number
  of the version changed.

## 2.6 — 2026-11-23

- Each release also carries `SHA256SUMS`, with the SHA-256 of the APK,
  and its OpenPGP signature `SHA256SUMS.asc`; 2.5 got them afterwards.
  Before tagging or pushing, `tools/update-py-words.py` checks every
  signature with only the public key, as a user would, and the signature
  of the tag, and stops if one fails.
- `tools/update-py-words.py` also releases changes of the app alone,
  with the same py-words, when the changelogs have an "Unreleased"
  section (2.5 was the first).

## 2.5 — 2026-11-23

- The menu no longer chooses between the web page and the dictionary on
  the phone: it has **Reload**, **Settings** and, with the web page,
  **Open in the browser**. The web page is now an option in
  **Settings** ("Use the web page…"), off unless chosen; the dictionary
  on the phone is always the default.
- A change to the web page while the dictionary on the phone was
  still loading left "Loading the dictionary…" over the page; no more.

## 2.4 — 2026-11-22

- py-words 3.30, in place of 3.29 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).
  The dictionary and its page are the same as in 3.29; only the number
  of the version changed.

## 2.3 — 2026-11-22

- py-words 3.29, in place of 3.28 ([its
  changes](https://github.com/nivaca/py-words/blob/main/CHANGELOG.md)).
  The dictionary and its page are the same as in 3.28; only the number
  of the version changed.
- `tools/update-py-words.py` puts the newest py-words in the app and
  releases the version of the app that carries it; the release tool of
  py-words runs it at the end of each release of py-words. The notes of
  each release say how to get the new versions by themselves with
  Obtainium.

## 2.2 — 2026-11-21

- The APK is now only for 64-bit ARM devices (`arm64-v8a`), the phones
  and tablets that run Android: it no longer carries Python for x86_64,
  where the app closed when Python started (seen in the emulator). It is
  about 28 MB instead of 42.
- A store listing and a build recipe for F-Droid, in
  `fastlane/metadata/android/` and `fdroid/`.
- The build no longer sets `android.useAndroidX=false`, which the
  Android plugin now warns about.

## 2.1 — 2026-11-21

- The phone is now the default source: the app starts with py-words on
  the phone, unless Online has been chosen in the menu.
- The releases are signed with OpenPGP, with the key that signs the
  packages of py-words (`py-words-signing-key.asc`): the tag, and the APK
  in a `.apk.asc` file made by the build.

## 2.0 — 2026-11-21

- py-words can now run on the phone, without the Internet: the app carries
  py-words 3.28 (from its GitHub repository, as a git submodule) and a
  Python 3.13 to run it (Chaquopy), and shows the same page as the site.
- A thin bar at the top says where py-words comes from; its menu changes
  between Online and On this phone, keeping the search on the screen, and
  has Reload and Open in the browser.
- When the site cannot be reached, the error screen offers the copy on the
  phone.
- Links to the site open in the source chosen.
- The APK is now about 42 MB, and needs a 64-bit device.

## 1.0 — 2026-11-21

- First version: the web version of py-words
  (<https://py-words.uniandes.edu.co>) full screen in a WebView, in light
  or dark mode as the system says.
- Pages of the site open in the app; other links open in the browser.
- Back returns to the previous page of the site.
- The settings of the site, kept in its cookie, stay from one use to the
  next.
- Lookup from other apps: selected text (*Look up in py-words*), shared
  text and links to the site.
- A screen with *Try again* when the site cannot be reached; English and
  Spanish interface.
