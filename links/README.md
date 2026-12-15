# Links page (books.wanderingmirages.com/links)

Everything on the page comes from `links.json`. Edit it by hand, or use the settings page at `/links/edit/` (not linked anywhere, noindex).

- `postsView`: `"list"` (default, titled "Latest") or `"grid"` (titled "Tap the post you saw", 3 columns).
- `posts`: newest first. Fields: `title`, `source` (line under the title in list view), `image` (put the file in `img/`), `alt`, `links`.
  - `links`: one entry goes straight to the URL. Several entries open a small sheet listing each `label` and `to` (destination name).
- `reading`: `show`, `title`, `author`, `cover`, `progress` (0 to 100, update by hand), `url`.
- `teaser`: `show`, `title`, `line`, `button`, `url`, `image`, `alt`, `until` (YYYY-MM-DD, hidden the day after).
- `more`: `awards` card, `buttons`, and `bookClub` (`show: false` switches it off; the `badge` word is the red "live" tag).
- `pinned.items`: label and URL. Keep them different from everything above.
- `social`: footer links.
- `sectionOrder`: the order of the sections, any of `posts`, `reading`, `more`, `pinned`, `teaser`. Currently posts, reading, more, pinned, teaser.
- Show or hide: `postsShow`, `reading.show`, `teaser.show`, `more.show`, `pinned.show` for sections; `show` on each post, each `more.items` entry and each `pinned.items` entry. A missing `show` means shown.
- `more.items`: in order. `type` is `card` (`title`, `line`, `url`), `pill` (`label`, `url`) or `club` (`label`, `badge`, `suffix`, `url`).
- Preview: `/links/?preview=1` shows the draft saved in this browser by the settings page. Without it the page always uses `links.json`.

## Settings page (`/links/edit/`)

- Drag the grip (or use the arrow buttons) to reorder sections and the items in posts, more and pinned. Switches show or hide.
- Edit the posts view, currently reading, teaser, and add or remove posts. The preview updates as you type.
- Save commits `links/links.json` to the repo through the GitHub API. Paste a GitHub token with write access to the repo once; it stays in this browser only (localStorage) and is never in the repo. The site updates about a minute after a save.
- Copy JSON is the fallback: paste the result into `links.json` by hand.
