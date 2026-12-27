# Project Notes — The Patrick Carr Show

Brand and content rules for this site. **Read before changing logos, photos, or brand styling.**

## Non-negotiable brand rules

1. **The logo must NOT be changed.** The Patrick Carr Show logo is a neon-sign design and must
   always stay that way — same artwork, same neon look. Do not recolor, redraw, flatten, or
   regenerate it. Use the provided files as-is:
   - `assets/img/logo-neon.png` — transparent background (primary, used on the dark site)
   - `assets/img/logo-neon-black.png` — black background version (social/share image)

2. **Photos of Patrick must always stay ultra-realistic.** Never run AI edits that distort his
   face or body. Small enhancements only (crop, light color/exposure, background cleanup).
   No reshaping, face swaps, body morphing, or generative changes.

## Key links

- Domain: https://thepatrickcarrshow.com
- YouTube: https://www.youtube.com/@ThePatrickCarr  (channel ID `UCQVALUBg3MEO2b__twd1KRQ`)
- Instagram (show = Patrick's personal): https://www.instagram.com/patrick_r_carr/
- Company: Blue Collar Media Group — https://bluecollarmediagroup.com
- Notification email: set in `js/config.js` (`notifyEmail`)

## Image inventory (`assets/img/`)

| File | What it is | Used on |
|------|-----------|---------|
| `logo-neon.png` | Show logo, transparent (neon) | Header, footer, favicon — all pages |
| `logo-neon-black.png` | Show logo, black bg | `og:image` social preview |
| `bcmg-logo.png` | Blue Collar Media Group logo | Footer "Powered by" badge |
| `patrick-stage.png` | Patrick speaking on stage | "Meet Your Host" section |
| `patrick-pointing.png` | Patrick pointing (transparent cutout) | Home CTA band |
| `patrick-presenting.png` | Patrick gesturing (transparent cutout) | Spare — available for future use |
| `patrick-profile.png` | Arms-crossed headshot (black bg) | Spare |
| `patrick-profile-black.png` | Headshot, black bg | Spare |
| `sponsor-patrick-*.webp` | Patrick in the Fix Orlando hat, cropped from their own transparent cutouts | Sponsorships pages |
| `sponsor-packet-cover.webp` | Page 1 of `sponsorship-packet.pdf`, small | Packet download on Sponsorships page |
| `show-thumbnail.png` | Pre-made blue thumbnail graphic | Not used (has its own background) |

Source of truth for the originals: Google Drive → shared "Pictures" folder
(`drive.google.com/drive/folders/1LABNFR8YQWHkB4BO0sroxFWyjtPXSgyN`).

## Where things live

- **Go-live settings** (links, email, YouTube, payments): `js/config.js`
- **Content** (tiers, products, businesses): `js/data.js`
- **Sponsorships offer**: `sponsorships.html`, `css/sponsorships.css`, `js/sponsor-config.js` (webhook + calendar)
- **Sponsorship packet PDF**: `sponsorship-packet.pdf` (one copy; the DM reply and the Sponsorships page both use it)
- **Florida News articles**: write `news/src/YYYY-MM-DD-slug.md`, then run `python3 tools/build_news.py`. It writes
  `news/<slug>.html` and `florida-news.html`; never edit those by hand. Patrick approves every article before it goes live.
- **Shared behavior** (nav, YouTube embed, tiers, footer/socials): `js/main.js`
- See `README.md` for full setup/deploy instructions.

## Writing a Florida News article

Each clip Patrick pulls from the show gets one article. Patrick chooses the clips; the work starts when Patrick
says they are up on YouTube (uploaded as Private).

1. Read the clip's transcript on YouTube for Patrick's quotes and opinions.
2. Check names and facts against that day's script (Google Drive, "Podcast Topics", folder by show date) and
   published reports. The script can be wrong.
3. Send Patrick one package per clip: title, description, thumbnail and article. Nothing goes public before approval.
4. After approval, the clip goes public and the article goes live with the clip at the top. Each links to the other.

Rules for the text:

- At least 500 words, third person, with a "Patrick's take" section that quotes Patrick from the clip.
- Quote Patrick only from the transcript. Fix caption misspellings and drop filler words, nothing else. Lines the
  show paraphrases on someone's behalf are not quotes.
- Link the published reports the facts come from.
- An arrest, charge or lawsuit is an allegation: say who alleges it, give the other side, and say if nobody has replied.
- `video` is the clip's YouTube ID. Add `start` (in seconds) only when embedding a full episode instead of a clip.
