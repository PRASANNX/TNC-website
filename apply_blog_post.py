import re

def update_blog_post():
    with open('blog-post.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. New Article Header
    new_header = """<!-- SECTION 1 - ARTICLE HEADER -->
<section class="post-header">
  <div class="post-header-inner">
    <div class="post-meta-top">
      <span class="post-cat">Neighbourhood Guide</span>
      <span class="post-dot">•</span>
      <span class="post-date">March 15, 2026</span>
    </div>
    <h1 class="post-title">Vijay Nagar: The Definitive Guide for Discerning Buyers</h1>
    <div class="post-author-line">
      By <a href="#" class="author-name">Prasann Sharma</a> 
      <span class="post-dot">•</span>
      8 min read
    </div>
  </div>
</section>"""
    
    content = re.sub(r'<!-- SECTION 1 - ARTICLE HEADER -->.*?<!-- SECTION 2 - HERO IMAGE -->', new_header + '\n\n<!-- SECTION 2 - HERO IMAGE -->', content, flags=re.DOTALL)

    # 2. New Hero Image (Cinematic)
    new_hero = """<!-- SECTION 2 - HERO IMAGE -->
<section class="post-hero-img-section">
  <div class="post-hero-img-wrap">
    <img src="https://images.unsplash.com/photo-1512917774080-9991f1c4c750?q=80&w=2070&auto=format&fit=crop" alt="Vijay Nagar Architecture">
  </div>
  <p class="post-hero-caption">Vijay Nagar, Indore — one of the city's most established residential corridors.</p>
</section>"""
    
    content = re.sub(r'<!-- SECTION 2 - HERO IMAGE -->.*?<!-- SECTION 3 - ARTICLE BODY -->', new_hero + '\n\n<!-- SECTION 3 - ARTICLE BODY -->', content, flags=re.DOTALL)

    # 3. New Article Body (with Drop Cap and Pull Quotes)
    new_body = """<!-- SECTION 3 - ARTICLE BODY -->
<section class="post-body">
  <div class="post-content-inner">
    
    <p class="post-p drop-cap">Vijay Nagar is Indore's most established residential and commercial corridor. If you're looking to buy a home in Indore — especially in the premium segment — this neighbourhood will inevitably come up in conversation. But what's it actually like to live here? Beyond the broker pitches and the marketing brochures, here's the honest truth.</p>
    
    <p class="post-p">We spent weeks walking through the area, talking to residents, checking infrastructure, and comparing prices. This guide is the result — no sugar-coating, no sales pitch. Just what you need to know.</p>

    <h2 class="post-h2">Location & Connectivity</h2>
    <p class="post-p">Vijay Nagar sits at the heart of Indore's most connected corridor. The AB Road location means you're never more than 15 minutes from anywhere that matters. Bombay Hospital is a 5-minute drive. The airport is 20 minutes. Rajwada and the old city are 10 minutes.</p>
    <p class="post-p">Auto-rickshaws and public transport are abundant. If you drive, parking is the one consistent complaint — but that's true of every popular neighbourhood in Indore.</p>

    <!-- Inline Image -->
    <figure class="post-inline-img">
      <img src="https://images.unsplash.com/photo-1628624747186-a941c476b7ef?q=80&w=1470&auto=format&fit=crop" alt="Local Amenities">
      <figcaption>The daily essentials infrastructure is complete.</figcaption>
    </figure>

    <h2 class="post-h2">What's Around You</h2>
    <p class="post-p">This is where Vijay Nagar truly shines. Within a 1-kilometer radius, you have access to everything: Sayaji Hotel, C21 Mall, multiple bank branches, medical facilities, schools (Delhi Public School, Emerald Heights are within reach), and more restaurants than you can try in a year.</p>
    
    <blockquote class="post-pull-quote">
      "Vijay Nagar doesn't need to prove anything anymore. It's the neighbourhood equivalent of quiet confidence."
    </blockquote>

    <h2 class="post-h2">The Real Estate Landscape</h2>
    <p class="post-p">Premium properties in Vijay Nagar range from ₹80 lakh for a 2BHK apartment to ₹3 crore+ for a premium 4BHK or independent floor. The sweet spot for most buyers is ₹1.2 - 1.8 crore for a well-designed 3BHK.</p>
    <p class="post-p">New developments are increasingly focused on quality over quantity. Developers know that Vijay Nagar buyers are discerning — they've seen it all and won't settle for mediocre finishes.</p>
    
    <ul class="post-list">
      <li>Well-connected via AB Road to all major destinations</li>
      <li>Established markets and daily essentials within walking distance</li>
      <li>Premium dining and hospitality options nearby</li>
      <li>Multiple healthcare facilities including Bombay Hospital</li>
    </ul>

    <h2 class="post-h2">Our Verdict</h2>
    <p class="post-p">Vijay Nagar is Indore's safest bet for premium residential real estate. It's not the cheapest, and it's not the most exciting for investors looking for 3x returns. But for people who want to live well, in a neighbourhood that works, with infrastructure they can rely on — it's hard to beat.</p>

    <!-- Tags & Share integrated elegantly at the bottom of the article body -->
    <div class="post-footer-meta">
      <div class="post-tags">
        <span class="tag">Vijay Nagar</span>
        <span class="tag">Neighbourhood Guide</span>
      </div>
      <div class="post-share">
        <span class="share-label">Share</span>
        <a href="#" class="share-icon">Copy Link</a>
        <a href="#" class="share-icon">WhatsApp</a>
      </div>
    </div>
  </div>
</section>"""
    
    content = re.sub(r'<!-- SECTION 3 - ARTICLE BODY -->.*?<!-- SECTION 6 - AUTHOR BIO -->', new_body + '\n\n<!-- SECTION 6 - AUTHOR BIO -->', content, flags=re.DOTALL)


    # 4. Refined Author Bio & Related Posts
    new_author = """<!-- SECTION 6 - AUTHOR BIO -->
<section class="post-author-section">
  <div class="post-author-inner">
    <div class="author-avatar-img">
      <!-- Imagine a classy grayscale portrait here -->
      <img src="https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?q=80&w=200&auto=format&fit=crop" alt="Prasann Sharma">
    </div>
    <div class="author-details">
      <h3 class="author-name-large">Prasann Sharma</h3>
      <p class="author-bio-p">Founder of The Neighbourhood Collective. Building a better, more transparent way to navigate premium real estate in Indore.</p>
      <div class="author-socials">
        <a href="https://prxsann.substack.com">Substack</a>
        <a href="https://www.instagram.com/theneighbourhoodcollective.in/">Instagram</a>
      </div>
    </div>
  </div>
</section>

<!-- SECTION 7 - RELATED POSTS -->
<section class="related-journal">
  <div class="related-journal-inner">
    <h2 class="related-h2">Continue Reading</h2>
    <div class="related-grid-flex">
      
      <a href="blog-post.html" class="related-card">
        <div class="related-img-wrap">
          <img src="https://images.unsplash.com/photo-1600607687920-4e2a09cf159d?q=80&w=1470&auto=format&fit=crop" alt="Market Insights">
        </div>
        <div class="related-meta">Market Insight</div>
        <h3 class="related-title">Indore Real Estate in 2026: Interpreting the Numbers</h3>
      </a>

      <a href="blog-post.html" class="related-card">
        <div class="related-img-wrap">
          <img src="https://images.unsplash.com/photo-1600566752355-35792bedcfea?q=80&w=1470&auto=format&fit=crop" alt="Buyer Guide">
        </div>
        <div class="related-meta">Buying Guide</div>
        <h3 class="related-title">10 Things Nobody Tells First-Time Buyers in Indore</h3>
      </a>

    </div>
  </div>
</section>"""
    
    content = re.sub(r'<!-- SECTION 6 - AUTHOR BIO -->.*?<!-- SECTION 8 - NEWSLETTER -->', new_author + '\n\n<!-- SECTION 8 - NEWSLETTER -->', content, flags=re.DOTALL)


    # 5. Insert New CSS
    css_to_insert = """
/* ======== EDITORIAL BLOG POST REFINEMENTS ======== */
.post-header { padding: 220px 60px 80px; text-align: center; max-width: 900px; margin: 0 auto; }
.post-meta-top { font-family: 'Montserrat', sans-serif; font-size: 10px; font-weight: 500; letter-spacing: 3px; color: #9EB18B; text-transform: uppercase; margin-bottom: 32px; display: flex; justify-content: center; gap: 16px; align-items: center; }
.post-dot { color: rgba(158,177,139,0.4); }
.post-cat { color: #2D3A2E; font-weight: 600; }
.post-title { font-family: 'Instrument Serif', serif; font-size: 72px; font-weight: 400; color: #2D3A2E; line-height: 1.1; margin-bottom: 40px; text-wrap: balance; }
.post-author-line { font-family: 'Inter', sans-serif; font-size: 14px; font-style: italic; color: #18251A; opacity: 0.8; display: flex; justify-content: center; gap: 12px; align-items: center; }
.author-name { font-weight: 600; font-style: normal; color: #2D3A2E; border-bottom: 1px solid rgba(45,58,46,0.2); transition: 0.3s; }
.author-name:hover { border-bottom-color: #2D3A2E; }

.post-hero-img-section { padding: 0 60px 100px; max-width: 1400px; margin: 0 auto; }
.post-hero-img-wrap { width: 100%; aspect-ratio: 21/9; overflow: hidden; background: rgba(35,61,0,0.05); }
.post-hero-img-wrap img { width: 100%; height: 100%; object-fit: cover; }
.post-hero-caption { font-family: 'Inter', sans-serif; font-size: 13px; font-style: italic; color: #18251A; opacity: 0.6; text-align: center; margin-top: 16px; }

.post-body { padding: 0 60px 100px; }
.post-content-inner { max-width: 720px; margin: 0 auto; }

.post-p { font-family: 'Inter', sans-serif; font-size: 20px; color: #18251A; line-height: 1.7; font-weight: 300; margin-bottom: 32px; }
.drop-cap { position: relative; }
.drop-cap::first-letter { font-family: 'Instrument Serif', serif; font-size: 110px; color: #233D00; float: left; line-height: 0.8; margin-right: 16px; margin-top: 8px; font-weight: 400; }

.post-h2 { font-family: 'Instrument Serif', serif; font-size: 44px; font-weight: 400; color: #2D3A2E; margin: 80px 0 32px; line-height: 1.2; }

.post-inline-img { margin: 60px 0; width: 100%; text-align: center; }
.post-inline-img img { width: 100%; height: auto; margin-bottom: 16px; }
.post-inline-img figcaption { font-family: 'Inter', sans-serif; font-size: 13px; font-style: italic; color: #18251A; opacity: 0.6; }

.post-pull-quote { font-family: 'Instrument Serif', serif; font-size: 48px; color: #233D00; text-align: center; line-height: 1.2; margin: 100px -60px; padding: 0 60px; position: relative; }
.post-pull-quote::before { content: ''; position: absolute; top: -30px; left: 50%; transform: translateX(-50%); width: 40px; height: 1px; background: #9EB18B; }

.post-list { list-style: none; margin: 40px 0; padding: 0; }
.post-list li { font-family: 'Inter', sans-serif; font-size: 18px; color: #18251A; font-weight: 300; line-height: 1.6; margin-bottom: 16px; padding-left: 24px; position: relative; }
.post-list li::before { content: '—'; position: absolute; left: 0; color: #9EB18B; }

.post-footer-meta { margin-top: 80px; padding-top: 40px; border-top: 1px solid rgba(35,61,0,0.1); display: flex; justify-content: space-between; align-items: center; }
.post-tags { display: flex; gap: 12px; }
.tag { font-family: 'Montserrat', sans-serif; font-size: 9px; font-weight: 500; letter-spacing: 2px; text-transform: uppercase; color: #2D3A2E; border: 1px solid rgba(45,58,46,0.2); padding: 6px 16px; transition: 0.3s; }
.tag:hover { background: #2D3A2E; color: #FFF5CA; border-color: #2D3A2E; }
.post-share { display: flex; gap: 20px; align-items: center; }
.share-label { font-family: 'Inter', sans-serif; font-size: 14px; font-style: italic; color: #18251A; opacity: 0.6; }
.share-icon { font-family: 'Montserrat', sans-serif; font-size: 10px; font-weight: 500; letter-spacing: 2px; text-transform: uppercase; color: #233D00; transition: color 0.3s; }
.share-icon:hover { color: #9EB18B; }

.post-author-section { background: rgba(35,61,0,0.03); padding: 100px 60px; }
.post-author-inner { max-width: 720px; margin: 0 auto; display: flex; gap: 40px; align-items: center; }
.author-avatar-img { width: 120px; height: 120px; border-radius: 50%; overflow: hidden; flex-shrink: 0; filter: grayscale(100%); transition: filter 0.5s; }
.author-avatar-img:hover { filter: grayscale(0%); }
.author-avatar-img img { width: 100%; height: 100%; object-fit: cover; }
.author-name-large { font-family: 'Instrument Serif', serif; font-size: 36px; color: #2D3A2E; margin-bottom: 12px; font-weight: 400; }
.author-bio-p { font-family: 'Inter', sans-serif; font-size: 16px; color: #18251A; opacity: 0.8; line-height: 1.6; margin-bottom: 20px; }
.author-socials { display: flex; gap: 20px; }
.author-socials a { font-family: 'Montserrat', sans-serif; font-size: 10px; font-weight: 500; letter-spacing: 2px; text-transform: uppercase; color: #9EB18B; transition: color 0.3s; }
.author-socials a:hover { color: #233D00; }

.related-journal { padding: 120px 60px; border-top: 1px solid #FFF; }
.related-journal-inner { max-width: 1200px; margin: 0 auto; }
.related-h2 { font-family: 'Instrument Serif', serif; font-size: 48px; color: #2D3A2E; text-align: center; margin-bottom: 80px; font-weight: 400; }
.related-grid-flex { display: flex; gap: 60px; justify-content: center; }
.related-card { width: 50%; max-width: 500px; display: flex; flex-direction: column; text-decoration: none; group; }
.related-img-wrap { width: 100%; aspect-ratio: 16/10; overflow: hidden; background: rgba(35,61,0,0.05); margin-bottom: 24px; }
.related-img-wrap img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.8s ease; }
.related-card:hover .related-img-wrap img { transform: scale(1.04); }
.related-meta { font-family: 'Montserrat', sans-serif; font-size: 9px; font-weight: 500; letter-spacing: 2px; text-transform: uppercase; color: #9EB18B; margin-bottom: 16px; border-bottom: 1px solid rgba(45,58,46,0.1); padding-bottom: 12px; }
.related-title { font-family: 'Instrument Serif', serif; font-size: 32px; color: #2D3A2E; line-height: 1.2; transition: color 0.3s; }
.related-card:hover .related-title { color: #9EB18B; }

@media (max-width: 900px) {
  .post-header { padding: 140px 24px 60px; }
  .post-title { font-size: 48px; }
  .post-hero-img-section { padding: 0 24px 60px; }
  .post-hero-img-wrap { aspect-ratio: 16/9; }
  .post-body { padding: 0 24px 80px; }
  .post-p { font-size: 18px; }
  .post-pull-quote { font-size: 32px; margin: 60px 0; padding: 0; }
  .post-footer-meta { flex-direction: column; gap: 32px; align-items: flex-start; }
  .post-author-section { padding: 60px 24px; }
  .post-author-inner { flex-direction: column; text-align: center; }
  .related-journal { padding: 80px 24px; }
  .related-grid-flex { flex-direction: column; }
  .related-card { width: 100%; max-width: 100%; }
}
"""

    content = content.replace('</style>', css_to_insert + '\n</style>')

    with open('blog-post.html', 'w', encoding='utf-8') as f:
        f.write(content)

if __name__ == '__main__':
    update_blog_post()
    print("blog-post.html updated successfully")
