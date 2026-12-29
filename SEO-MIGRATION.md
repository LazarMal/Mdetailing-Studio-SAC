# SEO migration checklist

Preview remains noindex,nofollow. Do not submit preview to Google.

Existing production routes: `/`, `/usluge`, `/o_nama`, `/galerija`, `/kontakt`. Preserve their search intent and URLs where possible. `/usluge` currently contains pricing; preserve that content or redirect to the equivalent price page only if the old route is retired. Confirm actual production routing before implementing redirects. Add canonical URLs and sitemap for final production routes only, remove noindex at launch, verify HTTP 200 and redirects, and submit sitemap in Search Console. Export existing query/page performance and indexed URLs before migration. Compare after launch.

Google Maps Place ID: ChIJqSoWubDbWkcRxMaYAe62X1Y. Verified listing on 2026-12-29: 5.0 / 64 reviews. Dated snapshot and paraphrased review themes in visible content; no invented quotes, no self-serving aggregateRating schema. Live updates require authorized Google Places API integration and attribution. WhatsApp link uses published telephone number; owner must verify it is registered to WhatsApp Business. Facebook profile not verified. Confirm opening hours (public sources differ) and service coverage before expanding location claims.

Production release: retain existing URLs, map new service URLs to deployed canonical addresses, generate sitemap.xml containing only canonical HTTP 200 indexable pages, add Sitemap: https://mdetailing.rs/sitemap.xml to production robots.txt, remove preview noindex only on authorized production deploy. Submit in Search Console; verify Google Business Profile website and categories. Do not create thin city doorway pages for unconfirmed service areas.

`sitemap.production.example.xml` is a draft for existing routes only; do not publish it as-is without verifying redirects and the final site URLs.
