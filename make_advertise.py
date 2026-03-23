import re

# Read about.html to use as a template
with open('about.html', 'r') as f:
    about_content = f.read()

# Extract from start to <!-- PAGE HERO -->
header_match = re.search(r'(.*?)(<!-- PAGE HERO -->)', about_content, re.DOTALL)
if header_match:
    header = header_match.group(1)
    
# Extract from <!-- FOOTER --> to end
footer_match = re.search(r'(<!-- FOOTER -->.*)', about_content, re.DOTALL)
if footer_match:
    footer = footer_match.group(1)

# Add Advertise CSS
css_to_add = """
/* ADVERTISE SPECIFIC */
.reach-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 40px; margin-top: 60px; }
.reach-item { padding: 40px; background: #fff; border: 1px solid rgba(24,37,26,0.05); }
.reach-title { font-family: 'Instrument Serif', serif; font-size: 28px; color: #233D00; margin-bottom: 16px; font-weight: 400; }
.reach-desc { font-family: 'Inter', sans-serif; font-size: 15px; color: #18251A; line-height: 1.6; opacity: 0.8; }

.opps-section { background: #fff; padding: 120px 60px; }
.opps-list { max-width: 800px; margin: 0 auto; }
.opp-item { padding: 40px 0; border-bottom: 1px solid rgba(35,61,0,0.1); display: flex; justify-content: space-between; align-items: baseline; gap: 40px; }
.opp-item:first-child { border-top: 1px solid rgba(35,61,0,0.1); }
.opp-title { font-family: 'Instrument Serif', serif; font-size: 32px; color: #233D00; font-weight: 400; width: 40%; flex-shrink: 0; }
.opp-desc { font-family: 'Inter', sans-serif; font-size: 16px; color: #18251A; line-height: 1.6; opacity: 0.8; }

.partners-section { background: #FFF5CA; padding: 120px 60px; }
.partners-inner { max-width: 1000px; margin: 0 auto; text-align: center; }
.partners-list { display: flex; flex-wrap: wrap; justify-content: center; gap: 24px; margin-top: 60px; }
.partner-tag { font-family: 'Montserrat', sans-serif; font-size: 11px; font-weight: 500; letter-spacing: 2px; text-transform: uppercase; color: #233D00; padding: 16px 32px; background: rgba(35,61,0,0.04); border-radius: 2px; border: 1px solid rgba(35,61,0,0.1); }

.cta-section { background: #2D3A2E; padding: 140px 60px; text-align: center; color: #FFF5CA; margin-top: 60px; }
.cta-title { font-family: 'Instrument Serif', serif; font-size: 64px; font-weight: 400; margin-bottom: 32px; }
.cta-desc { font-family: 'Inter', sans-serif; font-size: 18px; line-height: 1.6; opacity: 0.8; max-width: 500px; margin: 0 auto 48px; }
.cta-buttons { display: flex; justify-content: center; gap: 24px; }
.cta-btn-primary { font-family: 'Montserrat', sans-serif; font-size: 11px; font-weight: 500; letter-spacing: 2px; text-transform: uppercase; padding: 20px 40px; background: #9EB18B; color: #2D3A2E; transition: all 0.4s ease; text-decoration: none; display: inline-block; }
.cta-btn-primary:hover { background: #FFF5CA; }
.cta-btn-secondary { font-family: 'Montserrat', sans-serif; font-size: 11px; font-weight: 500; letter-spacing: 2px; text-transform: uppercase; padding: 20px 40px; border: 1px solid rgba(255,245,202,0.3); color: #FFF5CA; transition: all 0.4s ease; text-decoration: none; display: inline-block;}
.cta-btn-secondary:hover { border-color: #FFF5CA; }

@media(max-width:768px){
  .opp-item { flex-direction: column; gap: 16px; }
  .opp-title { width: 100%; }
  .cta-buttons { flex-direction: column; }
  .reach-grid { grid-template-columns: 1fr; }
}
</style>
"""

header = header.replace('</style>', css_to_add)

# Change Title
header = header.replace('<title>About — The Neighbourhood Collective</title>', '<title>Advertise — The Neighbourhood Collective</title>')
header = header.replace('<meta property="og:title" content="About — The Neighbourhood Collective">', '<meta property="og:title" content="Advertise — The Neighbourhood Collective">')


main_content = """
<!-- PAGE HERO -->
<div class="page-hero">
  <div class="page-hero-label">Advertise With Us</div>
  <h1 class="page-hero-title">Reach the people shaping premium real estate in Indore.</h1>
  <p class="page-hero-subtitle">The Neighbourhood Collective is a curated ecosystem for buyers, designers, developers, investors, and design-conscious audiences. We partner with aligned brands to tell stories that matter.</p>
</div>

<!-- WHY TNC -->
<section class="story-section">
  <div class="story-inner">
    <div class="story-label">Why TNC</div>
    <h2 class="story-title">Not Mass-Market Advertising</h2>
    <p class="story-text">We don't do banner ads, pop-ups, or irrelevant placements. Our audience comes to us for curation, trust, and a refined editorial presentation. When you partner with The Neighbourhood Collective, you align your brand with these same values.</p>
    <p class="story-text">We craft bespoke collaborations that feel organic to our platform and highly valuable to our community.</p>
  </div>
</section>

<!-- WHO YOU REACH -->
<section class="values-section">
  <div class="values-inner">
    <div class="story-label" style="color:#9EB18B; margin-bottom: 24px;">Audience</div>
    <h2 class="values-title" style="margin-bottom: 0;">Who You Reach</h2>
    <div class="reach-grid">
      <div class="reach-item">
        <div class="reach-title">Buyers</div>
        <div class="reach-desc">High-intent individuals looking for premium, thoughtfully designed properties in Indore.</div>
      </div>
      <div class="reach-item">
        <div class="reach-title">Designers</div>
        <div class="reach-desc">Leading architects and interior designers shaping the city's built environment.</div>
      </div>
      <div class="reach-item">
        <div class="reach-title">Developers</div>
        <div class="reach-desc">Quality-first builders developing the next generation of real estate projects.</div>
      </div>
      <div class="reach-item">
        <div class="reach-title">Investors</div>
        <div class="reach-desc">Sophisticated stakeholders focused on emerging, high-value neighborhoods.</div>
      </div>
      <div class="reach-item" style="grid-column: 1 / -1; max-width: 400px; margin: 0 auto; text-align: center;">
        <div class="reach-title">Enthusiasts</div>
        <div class="reach-desc">A design-conscious audience passionate about architecture, interiors, and lifestyle.</div>
      </div>
    </div>
  </div>
</section>

<!-- ADVERTISING OPPORTUNITIES -->
<section class="opps-section">
  <div class="story-inner" style="margin-bottom: 60px;">
    <div class="story-label">Opportunities</div>
    <h2 class="story-title">How We Collaborate</h2>
  </div>
  <div class="opps-list">
    <div class="opp-item">
      <div class="opp-title">Featured Placements</div>
      <div class="opp-desc">Highlight premium properties or developments directly to an active, high-intent buyer audience through our curated listings.</div>
    </div>
    <div class="opp-item">
      <div class="opp-title">Sponsored Editorial</div>
      <div class="opp-desc">In-depth stories, interviews, and features crafted by our team that seamlessly integrate your brand's narrative into The Journal.</div>
    </div>
    <div class="opp-item">
      <div class="opp-title">Directory Spotlight</div>
      <div class="opp-desc">Elevated visibility within The Collective directory, placing your services in front of active buyers and developers.</div>
    </div>
    <div class="opp-item">
      <div class="opp-title">Newsletter & Social</div>
      <div class="opp-desc">Dedicated features in our Substack dispatch and curated Instagram collaborations reaching a highly engaged community.</div>
    </div>
    <div class="opp-item">
      <div class="opp-title">Brand Partnerships</div>
      <div class="opp-desc">Bespoke integrations for lifestyle, banking, and luxury brands that add tangible value to our audience's property journey.</div>
    </div>
  </div>
</section>

<!-- WHO SHOULD WORK WITH US -->
<section class="partners-section">
  <div class="partners-inner">
    <div class="story-label">Ideal Partners</div>
    <h2 class="story-title" style="margin-bottom: 24px;">Who Should Work With Us</h2>
    <p class="story-text" style="max-width: 600px; margin: 0 auto; text-align: center;">We partner with organizations that share our commitment to quality, design, and transparency in Indore.</p>
    <div class="partners-list">
      <div class="partner-tag">Premium Developers</div>
      <div class="partner-tag">Architecture Studios</div>
      <div class="partner-tag">Interior Designers</div>
      <div class="partner-tag">Furniture & Home Brands</div>
      <div class="partner-tag">Banks & Loan Partners</div>
      <div class="partner-tag">Luxury Services</div>
      <div class="partner-tag">Hospitality Brands</div>
    </div>
  </div>
</section>

<!-- HOW WE WORK -->
<section class="story-section" style="text-align: center;">
  <div class="story-inner">
    <div class="story-label">Our Approach</div>
    <h2 class="story-title">Selective Partnerships</h2>
    <p class="story-text">We prioritize quality over quantity. Every collaboration on The Neighbourhood Collective must be a strong brand fit, ensuring that our audience receives content and recommendations they actually trust. If you have an idea for a custom collaboration, we are always open to a conversation.</p>
  </div>
</section>

<!-- CTA SECTION -->
<section class="cta-section">
  <h2 class="cta-title">Let's build something aligned.</h2>
  <p class="cta-desc">Reach out to discuss partnership opportunities, request our media kit, or explore how we can elevate your brand's presence in Indore.</p>
  <div class="cta-buttons">
    <a href="mailto:hello@theneighbourhoodcollective.in?subject=Media%20Kit%20Request" class="cta-btn-primary">Request Media Kit</a>
    <a href="index.html#contact" class="cta-btn-secondary">Contact Us</a>
  </div>
</section>

"""

with open('advertise.html', 'w') as f:
    f.write(header + main_content + footer)
    
print("advertise.html created")
