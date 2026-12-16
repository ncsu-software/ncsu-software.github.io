---
title: Publications
nav_order: 1
description: "Recent papers, publications, and news from NC State software engineering."
parent: For Researchers
---

{% include badges.html %}

# <i class="fa-solid fa-book-open" aria-hidden="true"></i> News & Publications

A couple of recent favorites per faculty member (alphabetical by
first name); [All Papers](papers.html) has the rest. For the full story, see each lab's own site — and for the
big picture, see [AI & SE @ NC State](ai.html).

{% assign faculty = site.data.people | where: "role", "faculty" | sort: "name" -%}
{% for f in faculty -%}
{% assign papers = site.data.papers | where: "favorite", true | where_exp: "p", "p.people[0] == f.slug" | sort: "order", "last" -%}
{% for p in papers -%}
- {% if p.award %}<i class="fa-solid fa-award gold" aria-hidden="true"></i><span class="sr-only">Award-winning paper. </span> {% endif %}
{%- for w in p.people %}{% unless forloop.first %} & {% endunless %}**{{ site.data.people[w].name }}**{% endfor %}: {% if p.url %}[{{ p.title }}]({{ p.url }}){% else %}{{ p.title }}{% endif %}, {{ p.venue | default: p.year }}
{%- if p.award or p.note %} —{% endif %}{% if p.award %} **{{ p.award }}**{% endif %}{% if p.note %} {{ p.note }}{% endif %}.
{% endfor -%}
{% endfor %}
