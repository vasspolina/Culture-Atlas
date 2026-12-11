// The report API for whistleblower reviews (server/, hosted on Fly.io; see "Hosting the report API on Fly.io" in docs/api.md).
// Reviews are read from it and written to it only through the review form on a place's record. Empty means the record
// shows no reviews and no form.
window.ATLAS_REPORT_API_URL = 'https://culture-atlas-reports.fly.dev';

// The address of the chat endpoint (the Worker in worker/, path /chat). With it set, visitors get live model answers without
// entering a key: the Worker runs an open model on Cloudflare Workers AI (gpt-oss-120b), so there is no key at all. Empty means the
// chat answers from the records, or from a visitor's own key if they add one in settings.
window.ATLAS_AI_PROXY_URL = 'https://culture-atlas-submissions.vasilievapolli.workers.dev/chat';

// Visit counting (assets/analytics.js): the count address of a GoatCounter site, e.g. 'https://culture-atlas.goatcounter.com/count'.
// No cookies and no third-party script; it sends the page path, the referring site and the screen width, and counts a record
// opened, a chat question asked (not its words) and Gossip mode switched on. Empty means nothing is counted or sent.
window.ATLAS_ANALYTICS_URL = 'https://culture-atlas.goatcounter.com/count';
