import re

def update_blog():
    with open('blog.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. New Hero Section & Filters
    new_hero = """<!-- HERO SECTION -->
<section class="blog-hero">
  <div class="blog-hero-label">The Journal</div>
  <h1 class="blog-hero-title">Thoughts & Observations</h1>
  <p class="blog-hero-subtitle">Insights, stories, and architectural perspectives from inside Indore's premium real estate market.</p>
  
  <!-- CATEGORY FILTERS (Moved inside hero for cleaner layout) -->
  <div class="blog-filters">
    <div class="filters-row">
      <a href="#" class="filter-tab active" data-filter="all">All Entries</a>
      <span class="filter-dot">•</span>
      <a href="#" class="filter-tab" data-filter="market">Market</a>
      <span class="filter-dot">•</span>
      <a href="#" class="filter-tab" data-filter="neighbourhood">Neighbourhoods</a>
      <span class="filter-dot">•</span>
      <a href="#" class="filter-tab" data-filter="design">Design & Architecture</a>
      <span class="filter-dot">•</span>
      <a href="#" class="filter-tab" data-filter="updates">The Collective</a>
    </div>
  </div>
</section>"""
    
    content = re.sub(r'<!-- HERO SECTION -->.*?<!-- FEATURED POST -->', new_hero + '\n\n<!-- FEATURED POST -->', content, flags=re.DOTALL)


    # 2. New Featured Post (Cinematic wide format)
    new_featured = """<!-- FEATURED POST -->
<section class="blog-featured">
  <div class="featured-inner">
    <a href="blog-post.html" class="featured-image-link">
      <img src="https://images.unsplash.com/photo-1600585154340-be6161a56a0c?q=80&w=2070&auto=format&fit=crop" alt="Featured Article" class="featured-img">
    </a>
    <div class="featured-content">
      <div class="featured-label">Featured Edition</div>
      <h2 class="featured-title"><a href="blog-post.html">Why Buying a Home in Indore Shouldn't Feel Like a Treasure Hunt</a></h2>
      <p class="featured-excerpt">The home buying process in our city is fundamentally broken. Here's how we're reshaping the narrative—and what you need to know before you begin looking.</p>
      <div class="featured-meta">
        <span>March 12, 2026</span>
        <span class="featured-meta-dot">•</span>
        <span>5 min read</span>
      </div>
      <a href="blog-post.html" class="featured-link">Read Journal Entry →</a>
    </div>
  </div>
</section>"""

    content = re.sub(r'<!-- FEATURED POST -->.*?<!-- BLOG POSTS GRID -->', new_featured + '\n\n<!-- BLOG POSTS GRID -->', content, flags=re.DOTALL)


    # 3. New Asymmetrical Grid Section
    new_grid = """<!-- BLOG POSTS GRID (Asymmetrical Editorial) -->
<section class="journal-grid-section">
  <div class="journal-grid">
    
    <!-- Entry 1 (Tall) -->
    <a href="blog-post.html" class="journal-card format-tall">
      <div class="journal-img-wrap">
        <img src="https://images.unsplash.com/photo-1512917774080-9991f1c4c750?q=80&w=1470&auto=format&fit=crop" alt="Vijay Nagar Guide">
      </div>
      <div class="journal-content">
        <div class="journal-meta">
          <span class="journal-cat">Neighbourhoods</span>
          <span class="journal-date">Mar 15, 2026</span>
        </div>
        <h3 class="journal-title">Vijay Nagar: The Definitive Guide for Discerning Buyers</h3>
        <p class="journal-excerpt">Everything you need to know about buying in Indore's most established residential corridor.</p>
      </div>
    </a>

    <!-- Entry 2 (Wide) -->
    <a href="blog-post.html" class="journal-card format-wide">
      <div class="journal-img-wrap">
        <img src="https://images.unsplash.com/photo-1600607687920-4e2a09cf159d?q=80&w=1470&auto=format&fit=crop" alt="Market Insights">
      </div>
      <div class="journal-content">
        <div class="journal-meta">
          <span class="journal-cat">Market Insight</span>
          <span class="journal-date">Mar 13, 2026</span>
        </div>
        <h3 class="journal-title">Indore Real Estate in 2026: Interpreting the Numbers</h3>
        <p class="journal-excerpt">Cutting through the broker hype to find real data on price trends and where smart money is moving.</p>
      </div>
    </a>

    <!-- Entry 3 (Square) -->
    <a href="blog-post.html" class="journal-card format-square">
      <div class="journal-img-wrap">
        <img src="https://images.unsplash.com/photo-1600566752355-35792bedcfea?q=80&w=1470&auto=format&fit=crop" alt="Buyer Guide">
      </div>
      <div class="journal-content">
        <div class="journal-meta">
          <span class="journal-cat">Buying Guide</span>
          <span class="journal-date">Mar 10, 2026</span>
        </div>
        <h3 class="journal-title">10 Things Nobody Tells First-Time Buyers in Indore</h3>
        <p class="journal-excerpt">From hidden costs to negotiation tactics to the paperwork nobody warns you about.</p>
      </div>
    </a>

    <!-- Entry 4 (Hero style inline) -->
    <a href="blog-post.html" class="journal-card format-full">
      <div class="journal-img-wrap">
        <img src="https://images.unsplash.com/photo-1600210491892-03d54c0aaf87?q=80&w=1470&auto=format&fit=crop" alt="Design">
      </div>
      <div class="journal-content">
        <div class="journal-meta">
          <span class="journal-cat">Design & Architecture</span>
          <span class="journal-date">Mar 08, 2026</span>
        </div>
        <h3 class="journal-title">Why Your Architect Deserves a Credit Line on Your Listing</h3>
        <p class="journal-excerpt">The case for elevating designers and architects in real estate presentations. How it adds tangible value.</p>
      </div>
    </a>

    <!-- Entry 5 (Tall) -->
    <a href="blog-post.html" class="journal-card format-tall">
      <div class="journal-img-wrap">
        <img src="https://images.unsplash.com/photo-1449844908441-8829872d2607?q=80&w=1470&auto=format&fit=crop" alt="South Indore">
      </div>
      <div class="journal-content">
        <div class="journal-meta">
          <span class="journal-cat">Neighbourhoods</span>
          <span class="journal-date">Mar 05, 2026</span>
        </div>
        <h3 class="journal-title">South Indore: The Emerging Residential Corridor</h3>
        <p class="journal-excerpt">Infrastructure upgrades and why South Indore might be the smartest buy in the city right now.</p>
      </div>
    </a>

    <!-- Entry 6 (Square offset) -->
    <a href="blog-post.html" class="journal-card format-square offset-down">
      <div class="journal-img-wrap">
        <img src="https://images.unsplash.com/photo-1574362848149-11496d93a7c7?q=80&w=1470&auto=format&fit=crop" alt="TNC Updates">
      </div>
      <div class="journal-content">
        <div class="journal-meta">
          <span class="journal-cat">The Collective</span>
          <span class="journal-date">Mar 01, 2026</span>
        </div>
        <h3 class="journal-title">The Foundation of The Neighbourhood Collective</h3>
        <p class="journal-excerpt">The story behind TNC. A frustrated house hunt, a broken process, and the decision to fix it.</p>
      </div>
    </a>

  </div>
  
  <div class="journal-load-more">
    <button class="nav-cta" style="background:transparent; border:1px solid #233D00;">Load Previous Entries</button>
  </div>
</section>"""

    content = re.sub(r'<!-- BLOG POSTS GRID -->.*?<!-- LOAD MORE BUTTON -->.*?</div>\n</section>', new_grid, content, flags=re.DOTALL)


    # 4. Insert New CSS
    css_to_insert = """
/* ======== EDITORIAL BLOG REFINEMENTS ======== */
.blog-hero { padding: 220px 60px 100px; text-align: center; max-width: 1000px; margin: 0 auto; }
.blog-hero-label { font-family: 'Montserrat', sans-serif; font-size: 11px; font-weight: 500; letter-spacing: 4px; color: #9EB18B; text-transform: uppercase; margin-bottom: 24px; }
.blog-hero-title { font-family: 'Instrument Serif', serif; font-size: 80px; font-weight: 400; color: #2D3A2E; line-height: 1; margin-bottom: 32px; }
.blog-hero-subtitle { font-family: 'Inter', sans-serif; font-size: 20px; color: #18251A; opacity: 0.8; max-width: 600px; margin: 0 auto 60px; line-height: 1.6; }

.blog-filters { margin-top: 60px; border-top: 1px solid rgba(35,61,0,0.1); padding-top: 40px; }
.filters-row { display: flex; justify-content: center; flex-wrap: wrap; gap: 24px; }
.filter-tab { font-family: 'Montserrat', sans-serif; font-size: 10px; font-weight: 500; letter-spacing: 2px; text-transform: uppercase; color: #9EB18B; padding-bottom: 4px; border-bottom: 1px solid transparent; transition: 0.4s; }
.filter-tab:hover, .filter-tab.active { color: #233D00; border-bottom-color: #233D00; }
.filter-dot { color: rgba(158,177,139,0.3); }

.blog-featured { padding: 0 60px 120px; }
.featured-inner { max-width: 1300px; margin: 0 auto; display: flex; flex-direction: column; gap: 40px; }
.featured-image-link { display: block; overflow: hidden; width: 100%; aspect-ratio: 21/9; }
.featured-img { width: 100%; height: 100%; object-fit: cover; transition: transform 1.2s ease-out; }
.featured-image-link:hover .featured-img { transform: scale(1.03); }
.featured-content { max-width: 800px; margin: 0 auto; text-align: center; }
.featured-label { font-family: 'Montserrat', sans-serif; font-size: 10px; font-weight: 500; letter-spacing: 3px; color: #9EB18B; text-transform: uppercase; margin-bottom: 20px; }
.featured-title { font-family: 'Instrument Serif', serif; font-size: 56px; line-height: 1.1; color: #2D3A2E; margin-bottom: 24px; }
.featured-title a { transition: opacity 0.3s; }
.featured-title a:hover { opacity: 0.7; }
.featured-excerpt { font-family: 'Inter', sans-serif; font-size: 18px; color: #18251A; line-height: 1.6; opacity: 0.8; margin-bottom: 32px; }
.featured-meta { font-family: 'Montserrat', sans-serif; font-size: 10px; font-weight: 500; letter-spacing: 2px; color: #9EB18B; text-transform: uppercase; display: flex; justify-content: center; align-items: center; gap: 16px; margin-bottom: 32px; }
.featured-link { font-family: 'Inter', sans-serif; font-style: italic; font-size: 15px; color: #233D00; border-bottom: 1px solid #233D00; padding-bottom: 4px; transition: opacity 0.3s; }
.featured-link:hover { opacity: 0.6; }

/* ASYMMETRICAL JOURNAL GRID */
.journal-grid-section { padding: 40px 60px 140px; max-width: 1400px; margin: 0 auto; }
.journal-grid { display: grid; grid-template-columns: repeat(12, 1fr); gap: 80px 40px; align-items: start; }

.journal-card { display: flex; flex-direction: column; text-decoration: none; group; }
.journal-img-wrap { width: 100%; overflow: hidden; margin-bottom: 24px; background: rgba(35,61,0,0.05); }
.journal-img-wrap img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.8s ease; }
.journal-card:hover .journal-img-wrap img { transform: scale(1.04); }

.journal-meta { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(35,61,0,0.1); padding-bottom: 12px; margin-bottom: 16px; font-family: 'Montserrat', sans-serif; font-size: 9px; font-weight: 500; letter-spacing: 2px; text-transform: uppercase; }
.journal-cat { color: #2D3A2E; font-weight: 600; }
.journal-date { color: #9EB18B; }
.journal-title { font-family: 'Instrument Serif', serif; font-size: 36px; line-height: 1.1; color: #2D3A2E; margin-bottom: 16px; transition: color 0.3s; }
.journal-card:hover .journal-title { color: #9EB18B; }
.journal-excerpt { font-family: 'Inter', sans-serif; font-size: 15px; color: #18251A; opacity: 0.7; line-height: 1.5; }

/* Asymmetrical Spanning Classes */
.format-tall { grid-column: span 5; }
.format-tall .journal-img-wrap { aspect-ratio: 3/4; }

.format-wide { grid-column: span 7; }
.format-wide .journal-img-wrap { aspect-ratio: 16/10; }

.format-square { grid-column: span 6; }
.format-square .journal-img-wrap { aspect-ratio: 1/1; }

.format-full { grid-column: span 12; display: grid; grid-template-columns: 1.5fr 1fr; gap: 60px; align-items: center; margin: 60px 0; }
.format-full .journal-img-wrap { margin-bottom: 0; aspect-ratio: 16/9; }
.format-full .journal-title { font-size: 48px; }

.offset-down { margin-top: 120px; }
.journal-load-more { text-align: center; margin-top: 100px; border-top: 1px solid rgba(35,61,0,0.1); padding-top: 60px;}

@media (max-width: 900px) {
  .blog-hero { padding: 140px 24px 60px; }
  .blog-hero-title { font-size: 48px; }
  .featured-image-link { aspect-ratio: 4/3; }
  .featured-title { font-size: 36px; }
  .journal-grid-section { padding: 0 24px 80px; }
  .journal-grid { display: flex; flex-direction: column; gap: 60px; }
  .format-full { display: flex; flex-direction: column; gap: 24px; margin: 0; }
  .offset-down { margin-top: 0; }
}
"""

    # Insert CSS before </style>
    content = content.replace('</style>', css_to_insert + '\n</style>')

    with open('blog.html', 'w', encoding='utf-8') as f:
        f.write(content)

if __name__ == '__main__':
    update_blog()
    print("blog.html updated successfully")
