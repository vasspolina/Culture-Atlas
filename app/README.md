# The iOS app

The atlas as an iOS app: the same site, bundled into a [Capacitor](https://capacitorjs.com) 9 shell. Nothing here
changes the website; `copy-web.mjs` copies the pages, `manifest.json`, `assets/` and `fonts/` from the repository root
into `app/www/` (not tracked), and Capacitor puts that folder inside the app.

- Bundle id: `com.leavingitonthetable.atlas`. Name on the home screen: "Leaving it" (the manifest's `short_name`).
- Icon: `resources/icon-1024.png`, the site's L on stone drawn at 1024 px, copied into
  `ios/App/App/Assets.xcassets/AppIcon.appiconset/`. The launch screen is plain white, like the page.
- The app's pages load from `capacitor://localhost`. The chat Worker and the report API accept that origin through
  `ALLOWED_ORIGINS` in `worker/wrangler.toml` and `fly.toml`; both need a deploy after a change there
  (`npx wrangler deploy` in `worker/`, `~/.fly/bin/flyctl deploy` at the root).
- Map tiles, the chat and reviews need the network; the records, pages and pictures are in the app.
- The page's service worker is not needed in the app (the files are already local); WebKit offers service workers in
  an app only to its app-bound domains, so the page should skip registering one. Check this on the first simulator run.

## Build

Needs Node 24 and Xcode 26. From `app/`:

```bash
npm install
npm run sync
npm run open
```

`npm run sync` copies the site again and updates the Xcode project; run it after every change to the site. In Xcode,
pick a simulator or a device and press Run. For the App Store: set your team under Signing & Capabilities, raise the
version and build number, then Product → Archive and upload from the Organizer.

To check that it compiles without opening Xcode: `ios/App/build-sim.sh` builds for the iOS Simulator into
`ios/App/build/` (ignored) and prints the path of `App.app`. It needs the iOS platform installed
(`xcodebuild -downloadPlatform iOS`, about 8.4 GB).
