---
layout: about-bilingual
title: About
permalink: /en/
lang: en
translation_key: about
display_name: Bahadır Yüzbaşı, PhD
subtitle: Professor of Statistics and Econometrics
university: Fırat University
department: Department of Statistics, Faculty of Science
membership: Elected Member, International Statistical Institute (2023–)
cv_file: Bahadir-Yuzbasi-CV.pdf
profile:
  image: project-team/tubitak-1001-2026/bahadir-yuzbasi-card-v3.jpg
  image_alt: Portrait of Bahadır Yüzbaşı
description: Bahadır Yüzbaşı is a Professor of Statistics and Econometrics at Fırat University working on high-dimensional inference, functional and spatial data analysis, and statistical learning.
keywords: Bahadır Yüzbaşı, statistics, econometrics, high-dimensional inference, functional data analysis, spatial statistics, machine learning

selected_papers: false
social: true

announcements:
  enabled: false
  scrollable: false
  limit: 3

latest_posts:
  enabled: false
---

{% assign root = '/en/' %}
{% include signature-research.liquid %}

<section class="featured-works" aria-labelledby="featured-works-title">
  <p class="section-eyebrow">FEATURED WORK</p>
  <div class="featured-works__heading">
    <h2 id="featured-works-title">Books</h2>
    <a href="{{ '/en/publications/#books-title' | relative_url }}">All books </a>
  </div>
  <article class="featured-work featured-work--book">
    <div class="featured-work__citation">{% bibliography --query @book[selected=true] %}</div>
    {% assign book = site.data.featured_works.books.ahmed_post-shrinkage_2023 %}
    <p class="featured-work__links"><a href="{{ book.publisher_url }}" target="_blank" rel="noopener">Publisher page</a></p>
    <div class="featured-work__reviews">
      <p>Reviews in international journals</p>
      <ul>
        {% for review in book.reviews %}
          <li><a href="{{ review.url }}" target="_blank" rel="noopener">{{ review.journal }} — {{ review.reviewer }} ({{ review.year }})</a></li>
        {% endfor %}
      </ul>
    </div>
  </article>

  <div class="featured-works__heading featured-works__articles-title">
    <h2 id="selected-publications">Selected publications</h2>
    <a href="{{ '/en/publications/' | relative_url }}">All publications </a>
  </div>
  <article class="featured-work featured-work--publications">
    <div class="featured-work__citation">{% bibliography --query @article[selected=true] %}</div>
  </article>
</section>

{% include research-library.liquid %}

{% include signature-news.liquid %}
