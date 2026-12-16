---
title: Alumni
nav_order: 5
description: "Where NC State software engineering graduates go."
parent: For Students
---

{% include badges.html %}

# <i class="fa-solid fa-user-graduate" aria-hidden="true"></i> Alumni

Where our graduates went next. (Faculty: send us more!)

{% assign labs = site.data.labs | where_exp: "l", "l.key" | sort: "key" -%}
{% for lab in labs -%}
{% assign grads = site.data.people | where: "lab", lab.key | where: "role", "alumni" | sort: "name" -%}
{% if grads.size > 0 -%}
{% assign faces = grads | where_exp: "p", "p.photo" -%}
{% assign told = grads | where_exp: "p", "p.bio" -%}
{% assign listed = grads | where_exp: "p", "p.now" -%}

## {{ lab.name }} ({{ site.data.people[lab.lead].name }})

{% if faces.size > 0 -%}
<div class="faces">
{%- for p in faces %}
  <div class="face"><img src="{{ p.photo | relative_url }}" alt="{{ p.name }}"><b>{{ p.name }}</b><span>{{ lab.name | remove: " Lab" }}, {{ p.degree }} {{ p.year }}</span></div>
{%- endfor %}
</div>
{% endif %}
{% for p in told -%}
- **{{ p.name }}** ({{ p.degree }} {{ p.year }}, {{ lab.name }}){% assign first = p.bio | slice: 0 %}{% if first == ":" %}{{ p.bio }}{% else %}{{ p.bio | prepend: " " }}{% endif %}
{% endfor %}
{% if listed.size > 0 -%}
PhD graduates, and where they are now.

| Year | Name | Where now |
|------|------|-----------|
{% assign years = listed | group_by: "year" | sort: "name" | reverse -%}
{% for y in years -%}
{% for p in y.items -%}
| {% if forloop.first %}{{ y.name }}{% endif %} | {{ p.name }} | {{ p.now | escape }} |
{% endfor -%}
{% endfor -%}
{: .tight}
{% endif %}
{% endif -%}
{% endfor %}
