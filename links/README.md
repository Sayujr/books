# Links page (books.wanderingmirages.com/links)

Everything on the page comes from `links.json`. Edit it, commit, push.

- `postsView`: `"list"` (default, titled "Latest") or `"grid"` (titled "Tap the post you saw", 3 columns).
- `posts`: newest first. Fields: `title`, `source` (line under the title in list view), `image` (put the file in `img/`), `alt`, `links`.
  - `links`: one entry goes straight to the URL. Several entries open a small sheet listing each `label` and `to` (destination name).
- `reading`: `show`, `title`, `author`, `cover`, `progress` (0 to 100, update by hand), `url`.
- `teaser`: `show`, `title`, `line`, `button`, `url`, `image`, `alt`, `until` (YYYY-MM-DD, hidden the day after).
- `more`: `awards` card, `buttons`, and `bookClub` (`show: false` switches it off; the `badge` word is the red "live" tag).
- `pinned.items`: label and URL. Keep them different from everything above.
- `social`: footer links.
