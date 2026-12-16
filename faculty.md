---
title: "Faculty & Labs"
nav_order: 3
description: "The eight software engineering labs at NC State and the faculty who lead them."
parent: For Researchers
---

{% include badges.html %}

# <i class="fa-solid fa-people-group" aria-hidden="true"></i> Faculty & Labs


Alphabetical, by first name. (Bios are drafts — each prof should
edit their own paragraph.)

|  |  |
|--|--|
{% assign faculty = site.data.people | where: "role", "faculty" | sort: "name" -%}
{% for p in faculty -%}
| <img src="{{ p.photo | relative_url }}" class="headshot" width="100" alt="{{ p.name }}"> | **{{ p.name }}** ({{ p.email }}) {{ p.bio }} |
{% endfor -%}
{:.plain}
