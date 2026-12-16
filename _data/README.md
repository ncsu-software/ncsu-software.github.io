# Site data

One file per thing. Edit the file and every page that shows it updates.
Pages hold layout and prose; facts live here.

| Folder | One file per | Shown on |
|--------|--------------|----------|
| `people/` | person: faculty, student, visitor, alum | Faculty & Labs, Directory, Alumni, sidebar |
| `labs/` | lab | Directory and Alumni headings, sidebar links, Pick an Advisor |
| `papers/` | paper | News & Publications |
| `projects/` | tool or dataset | Tools |
| `pics/` | slideshow photo | Home, Student Life |

Also here: `partners.yml` (Partners) and `topics.yml` (Pick an Advisor).

## Rules

- Files refer to each other by file name: a person's `lab: irl` means
  `labs/irl.yml`; a paper's `people: [tim-menzies]` means
  `people/tim-menzies.yml`. A misspelled reference fails silently (blank
  name, or a missing entry), so check the page.
- `slug` (people) and `key` (labs) must equal the file name.
- Put quotes around names and titles. Text after `bio: >-` needs none.
- Image files stay in `/img`: Jekyll does not publish `_data/`.

## Fields

**people**: `name`, `slug`, `role` (`faculty`, `student`, `visitor`,
`alumni`), `lab`, `email`, `url` (home page), `photo` (leave out for a
placeholder), `bio`.
- Students: `note` (shown after the name); `pending: true` until they
  write a bio.
- Faculty: `bio` continues the sentence after the name and email, so it
  starts "runs [Lab](...)". Their links come from the lab's `url`.
- Alumni: `degree`, `year`, and `now` (a row in the table) or `bio` (a
  bullet that continues the sentence after the name). One of the two is
  required to be listed. When a student graduates, edit the same file.

**labs**: `key`, `name`, `label` (the name on Pick an Advisor, if
different), `lead` (a person), `url`.

**papers**: `title`, `people` (our faculty; the paper is listed under the
first), `venue`, `year`, `url`, `award` (adds the gold badge), `note`,
`order` (position among that person's papers; no order = last).

**projects**: `name`, `lab`, `url`, `note` (shown in brackets).

**pics**: `file`, `caption`, `alt` (if different from the caption),
`page` (`home` or `student-life`), `order`.
