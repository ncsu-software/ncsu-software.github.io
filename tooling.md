---
title: Tools
parent: For Industry
nav_order: 1
permalink: /tools.html
description: "Tools and data shipped by NC State software engineering."
---

{% include badges.html %}

# <i class="fa-solid fa-screwdriver-wrench" aria-hidden="true"></i> Tools

{% assign projects = site.data.projects | where_exp: "p", "p.name" | sort_natural: "name" -%}
<div class="tools" markdown="span"><span class="toolhead"><i class="fa-solid fa-screwdriver-wrench" aria-hidden="true"></i> **tools &amp; data**</span><span class="toolcols">{% for p in projects %}<span class="dot">[{{ p.name }}]({{ p.url }}){% if p.note %} ({{ p.note }}){% endif %}.</span>{% endfor %}<span class="dot">More: [HFXE lab](https://skuttal.github.io/skk/research.html) (PairEquity, Idea Garden, Pipes Plumber, and others).</span></span></div>
