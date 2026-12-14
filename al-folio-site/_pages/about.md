---
layout: about-bilingual
title: Hakkımda
permalink: /
lang: tr
translation_key: about
display_name: Prof. Dr. Bahadır Yüzbaşı
subtitle: İstatistik ve Ekonometri Profesörü
university: Fırat Üniversitesi
department: Fen Fakültesi, İstatistik Bölümü
membership: Uluslararası İstatistik Enstitüsü Seçilmiş Üyesi (2023–)
cv_file: Bahadir-Yuzbasi-CV-TR.pdf
profile:
  image: project-team/tubitak-1001-2026/bahadir-yuzbasi-card-v3.jpg
  image_alt: Prof. Dr. Bahadır Yüzbaşı portresi

selected_papers: false
social: true

announcements:
  enabled: false
  scrollable: false
  limit: 3

latest_posts:
  enabled: false
---

{% assign root = '/' %}
{% include signature-research.liquid %}

<section class="featured-works" aria-labelledby="featured-works-title">
  <p class="section-eyebrow">SEÇİLMİŞ ÇALIŞMALAR</p>
  <div class="featured-works__heading">
    <h2 id="featured-works-title">Kitaplar</h2>
    <a href="{{ '/publications/#books-title' | relative_url }}">Tüm kitaplar </a>
  </div>
  <article class="featured-work featured-work--book">
    <div class="featured-work__citation">{% bibliography --query @book[selected=true] %}</div>
    {% assign book = site.data.featured_works.books.ahmed_post-shrinkage_2023 %}
    <p class="featured-work__links"><a href="{{ book.publisher_url }}" target="_blank" rel="noopener">Yayınevi sayfası</a></p>
    <div class="featured-work__reviews">
      <p>Uluslararası dergi değerlendirmeleri</p>
      <ul>
        {% for review in book.reviews %}
          <li><a href="{{ review.url }}" target="_blank" rel="noopener">{{ review.journal }} — {{ review.reviewer }} ({{ review.year }})</a></li>
        {% endfor %}
      </ul>
    </div>
  </article>

  <div class="featured-works__heading featured-works__articles-title">
    <h2 id="selected-publications">Seçilmiş yayınlar</h2>
    <a href="{{ '/publications/' | relative_url }}">Tüm yayınlar </a>
  </div>
  <article class="featured-work featured-work--publications">
    <div class="featured-work__citation">{% capture articles %}{% bibliography --query @article[selected=true] %}{% endcapture %}{{ articles | replace: '>Website</a>', '>Paket sitesi</a>' | replace: '>Code</a>', '>Kod</a>' }}</div>
  </article>
</section>

{% include research-library.liquid %}

{% include signature-news.liquid %}
