---
title: All Papers
nav_order: 2
description: "Papers by NC State software engineering faculty, by year."
parent: For Researchers
---

{% include badges.html %}

# <i class="fa-solid fa-layer-group" aria-hidden="true"></i> All Papers

Published papers by our faculty since 2026, plus some earlier favorites.
For a shorter list, see [News & Publications](pubs.html); for the full
record, see each [lab's own site](faculty.html).

{% assign years = site.data.papers | where_exp: "p", "p.title" | group_by: "year" | sort: "name" | reverse -%}
{% for y in years -%}

## {{ y.name }}

<ul>
{%- assign papers = y.items | sort_natural: "title" -%}
{%- for p in papers %}
<li>{% if p.award %}<i class="fa-solid fa-award gold" aria-hidden="true"></i><span class="sr-only">Award-winning paper. </span> {% endif %}{% if p.url %}<a href="{{ p.url | escape }}">{{ p.title | escape }}</a>{% else %}{{ p.title | escape }}{% endif %}, {{ p.venue | default: p.year | escape }} ({% for w in p.people %}{{ site.data.people[w].name }}{% unless forloop.last %}, {% endunless %}{% endfor %}).{% if p.award %} <strong>{{ p.award | escape }}</strong>.{% endif %}</li>
{%- endfor %}
</ul>
{% endfor %}
