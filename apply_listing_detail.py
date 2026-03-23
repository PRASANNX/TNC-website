import re

filepath = '/Users/prasannxabhi/Desktop/Untitled folder/listing.html'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# We are going to completely replace everything between <!-- PAGE HERO --> and <!-- FOOTER -->
# And we will also inject the new CSS styles at the bottom of the <style> block.

new_html = """<!-- PROPERTY HERO TITLE -->
<section class="property-hero-title">
  <div class="prop-hero-meta">
    <span class="prop-price">₹14.5 Cr</span>
    <span class="prop-status">Available</span>
  </div>
  <h1 class="prop-main-title">43 Union Street</h1>
  <h2 class="prop-sub-location">Vijay Nagar, Indore 452010</h2>
</section>

<!-- MAIN HERO IMAGE -->
<section class="property-hero-image">
  <img src="https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?q=80&w=2653&auto=format&fit=crop" alt="43 Union Street Exterior">
</section>

<!-- INTRO EDITORIAL -->
<section class="property-intro">
  <p class="property-intro-text">
    Set on one of the most cherished thoroughfares in Indore's Vijay Nagar, 43 Union Street is a beautifully considered home that reflects thoughtful architectural touch. The refined four-bedroom, five-bathroom residence layers warmth with architectural clarity, where light and materiality are delicately balanced to enhance everyday living. Moments from cafes, parks, and transport, it offers the ideal urban lifestyle, simultaneously intimate and connected, a space designed to feel inherently timeless yet utterly contemporary.
  </p>
</section>

<!-- TWO COLUMN DETAILS -->
<section class="property-details-split container">
  <div class="prop-specs-col">
    <div class="spec-group">
      <div class="spec-label">Price</div>
      <div class="spec-value">₹14.5 Cr</div>
    </div>
    <div class="spec-group">
      <div class="spec-label">Bedrooms</div>
      <div class="spec-value">4</div>
    </div>
    <div class="spec-group">
      <div class="spec-label">Bathrooms</div>
      <div class="spec-value">5 + Powder</div>
    </div>
    <div class="spec-group">
      <div class="spec-label">Internal Area</div>
      <div class="spec-value">6,200 sqft</div>
    </div>
    <div class="spec-group">
      <div class="spec-label">Parking</div>
      <div class="spec-value">3 Cars (Basement)</div>
    </div>
    <div class="spec-group">
      <div class="spec-label">Possession</div>
      <div class="spec-value">Ready to Move</div>
    </div>
  </div>
  <div class="prop-desc-col">
    <h3 class="desc-heading">The Home</h3>
    <p class="desc-text">
      The architecture embraces a robust yet elegant palette. Externally, dark timber battens and rendered masonry create a quiet street presence. Inside, the sequence of spaces unfolds gracefully, revealing expansive living zones anchored by a sculptural staircase and a central courtyard that draws northern light deep into the floorplan.
    </p>
    <h3 class="desc-heading">What Stands Out</h3>
    <p class="desc-text">
      The kitchen is conceived as a piece of fine furniture, featuring monolithic stone benches and integrated premium appliances. It serves as the heart of the home, oriented to maintain connection with both the casual dining area and the lush landscaping outdoors. Upstairs, the master suite is a true sanctuary, complete with a walk-in wardrobe and a spa-like ensuite dressed in natural stone.
    </p>
  </div>
</section>

<!-- EDITORIAL SPREAD -->
<section class="editorial-spread">
  <div class="spread-image">
    <img src="https://images.unsplash.com/photo-1600585154340-be6161a56a0c?q=80&w=2670&auto=format&fit=crop" alt="Interior Details">
  </div>
  <div class="spread-text">
    <h3 class="spread-title">Curated Interiors</h3>
    <p class="spread-desc">
      Every detail has been rigorously detailed. Custom joinery, European oak flooring, and brass accents establish a cohesive language throughout the home. The integration of high-end home automation and concealed climate control ensures modern convenience remains invisible.
    </p>
  </div>
</section>

<!-- GALLERY -->
<section class="curated-gallery container">
  <div class="gallery-grid">
    <img src="https://images.unsplash.com/photo-1600566753190-17f0baa2a6c3?q=80&w=2670&auto=format&fit=crop" class="gal-img gal-landscape" alt="Living Room">
    <img src="https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?q=80&w=2574&auto=format&fit=crop" class="gal-img gal-portrait" alt="Kitchen">
    <img src="https://images.unsplash.com/photo-1600573472591-ee6bfc69b3d4?q=80&w=2650&auto=format&fit=crop" class="gal-img gal-landscape" alt="Bedroom">
  </div>
</section>

<!-- FLOOR PLAN -->
<section class="floor-plan-section container">
  <div class="floor-plan-header">
    <h3 class="fp-title">Floor Plan</h3>
    <p class="fp-desc">Indicative layout of the primary residence.</p>
  </div>
  <div class="floor-plan-frame">
    <img src="https://images.unsplash.com/photo-1594904578869-c011783103c7?q=80&w=2000&auto=format&fit=crop" alt="Floor Plan rendering styling" style="filter: grayscale(1) opacity(0.8) contrast(1.2);">
  </div>
</section>

<!-- NEIGHBOURHOOD -->
<section class="neighbourhood-note">
  <div class="hood-inner container">
    <div class="hood-text-col">
      <div class="hood-label">The Area</div>
      <h3 class="hood-title">Life in Vijay Nagar</h3>
      <p class="hood-desc">
        Positioned in one of Indore's most established and tightly-held pockets, this address offers immediate proximity to the city's finest dining, premium retail, and leading educational institutions. Yet, set back from the arterial roads, it maintains a whisper-quiet atmosphere, blending cosmopolitan convenience with suburban tranquility.
      </p>
      <div class="hood-tags">
        <span>Walking distance to C21 Mall</span>
        <span>5 mins to Bombay Hospital</span>
        <span>Easy access to BRTS</span>
      </div>
    </div>
    <div class="hood-map-col">
      <div class="map-placeholder">
        <img src="https://images.unsplash.com/photo-1524661135-423995f22d0b?q=80&w=2674&auto=format&fit=crop" alt="Map area" style="width: 100%; height: 100%; object-fit: cover; filter: sepia(0.2) grayscale(0.5);">
      </div>
    </div>
  </div>
</section>

<!-- ENQUIRY CTA -->
<section class="property-enquiry">
  <div class="enquiry-inner container">
    <div class="enquiry-agent">
      <p class="agent-label">Represented By</p>
      <h4 class="agent-name">The Neighbourhood Collective</h4>
      <p class="agent-contact">hello@tnc.in<br>+91 6263 207 457</p>
    </div>
    <div class="enquiry-actions">
      <h4 class="action-heading">Schedule a Private Viewing</h4>
      <p class="action-desc">Experience 43 Union Street in person. Private inspections are available by appointment only.</p>
      <div class="action-buttons">
        <a href="mailto:hello@tnc.in" class="btn-enquire">Email Agent</a>
        <a href="https://wa.me/916263207457" class="btn-whatsapp">WhatsApp Us</a>
      </div>
    </div>
  </div>
</section>"""

# Replace old listings grid
content = re.sub(r'<!-- PAGE HERO -->(.*?)<!-- FOOTER -->', new_html + '\n\n<!-- FOOTER -->', content, flags=re.DOTALL)

# Add CSS for the new layout
new_css = """/* PROPERTY DETAIL EDITORIAL CSS */
.property-hero-title { padding: 220px 60px 80px; max-width: 1400px; margin: 0 auto; text-align: center; background: #FFF5CA; }
.prop-hero-meta { display: flex; justify-content: center; gap: 32px; font-family: 'Montserrat', sans-serif; font-size: 11px; font-weight: 500; letter-spacing: 3px; text-transform: uppercase; color: #2D3A2E; margin-bottom: 40px; }
.prop-status { color: #9EB18B; }
.prop-main-title { font-family: 'Instrument Serif', serif; font-size: 96px; color: #2D3A2E; margin: 0; line-height: 1; font-weight: 400; letter-spacing: -1px; }
.prop-sub-location { font-family: 'Inter', sans-serif; font-size: 24px; color: #18251A; opacity: 0.6; font-weight: 300; margin-top: 24px; }

.property-hero-image { width: 100%; padding: 0 40px; }
.property-hero-image img { width: 100%; height: 85vh; object-fit: cover; }

.property-intro { padding: 120px 60px; display: flex; justify-content: center; background: #FFF5CA; }
.property-intro-text { font-family: 'Inter', sans-serif; font-size: 24px; line-height: 1.8; color: #18251A; font-weight: 300; max-width: 900px; text-align: left; }

.property-details-split { padding: 100px 60px; display: flex; gap: 120px; align-items: flex-start; }
.prop-specs-col { flex: 0 0 350px; border-top: 1px solid rgba(45,58,46,0.15); }
.spec-group { display: flex; justify-content: space-between; padding: 20px 0; border-bottom: 1px solid rgba(45,58,46,0.1); }
.spec-label { font-family: 'Montserrat', sans-serif; font-size: 10px; font-weight: 500; letter-spacing: 2px; text-transform: uppercase; color: #9EB18B; }
.spec-value { font-family: 'Inter', sans-serif; font-size: 14px; color: #2D3A2E; font-weight: 500; text-align: right; }

.prop-desc-col { flex: 1; }
.desc-heading { font-family: 'Instrument Serif', serif; font-size: 40px; color: #2D3A2E; margin: 0 0 24px; font-weight: 400; }
.desc-text { font-family: 'Inter', sans-serif; font-size: 18px; line-height: 1.8; color: #18251A; opacity: 0.8; font-weight: 300; margin-bottom: 64px; max-width: 700px; }

.editorial-spread { display: flex; align-items: stretch; background: #FFFFFF; border-top: 1px solid rgba(45,58,46,0.08); }
.spread-image { flex: 1.2; }
.spread-image img { width: 100%; height: 100%; min-height: 600px; object-fit: cover; }
.spread-text { flex: 1; padding: 120px 80px; display: flex; flex-direction: column; justify-content: center; background: #FFFFFF; }
.spread-title { font-family: 'Instrument Serif', serif; font-size: 56px; color: #2D3A2E; margin: 0 0 32px; font-weight: 400; }
.spread-desc { font-family: 'Inter', sans-serif; font-size: 20px; line-height: 1.7; color: #18251A; font-weight: 300; }

.curated-gallery { padding: 160px 60px; }
.gallery-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 40px; }
.gal-img { width: 100%; height: auto; object-fit: cover; }
.gal-landscape { grid-column: span 2; height: 80vh; margin-bottom: 40px; }
.gal-portrait { grid-column: span 1; aspect-ratio: 3/4; }

.floor-plan-section { padding: 120px 60px; text-align: center; border-top: 1px solid rgba(45,58,46,0.1); }
.floor-plan-header { margin-bottom: 64px; }
.fp-title { font-family: 'Instrument Serif', serif; font-size: 48px; color: #2D3A2E; margin: 0 0 16px; font-weight: 400; }
.fp-desc { font-family: 'Montserrat', sans-serif; font-size: 10px; font-weight: 500; letter-spacing: 3px; text-transform: uppercase; color: #9EB18B; }
.floor-plan-frame { max-width: 900px; margin: 0 auto; padding: 40px; background: #FFFFFF; border: 1px solid rgba(45,58,46,0.05); }
.floor-plan-frame img { width: 100%; height: auto; mix-blend-mode: multiply; }

.neighbourhood-note { background: #2D3A2E; padding: 160px 0; color: #FFF5CA; }
.hood-inner { display: flex; gap: 100px; align-items: center; }
.hood-text-col { flex: 1; }
.hood-label { font-family: 'Montserrat', sans-serif; font-size: 10px; font-weight: 500; letter-spacing: 4px; text-transform: uppercase; color: #9EB18B; margin-bottom: 32px; }
.hood-title { font-family: 'Instrument Serif', serif; font-size: 64px; color: #FFF5CA; margin: 0 0 32px; font-weight: 400; line-height: 1; }
.hood-desc { font-family: 'Inter', sans-serif; font-size: 20px; line-height: 1.8; color: rgba(255,245,202,0.8); font-weight: 300; margin-bottom: 48px; }
.hood-tags { display: flex; flex-direction: column; gap: 16px; border-top: 1px solid rgba(158,177,139,0.2); padding-top: 32px; }
.hood-tags span { font-family: 'Montserrat', sans-serif; font-size: 11px; font-weight: 500; letter-spacing: 1px; color: #9EB18B; text-transform: uppercase; display: flex; align-items: center; gap: 12px; }
.hood-tags span::before { content: ''; width: 4px; height: 4px; border-radius: 50%; background: #FFF5CA; }
.hood-map-col { flex: 1; }
.map-placeholder { aspect-ratio: 4/3; width: 100%; background: #e0d9ce; position: relative; overflow: hidden; }

.property-enquiry { padding: 160px 60px; background: #FFF5CA; }
.enquiry-inner { display: flex; justify-content: space-between; align-items: flex-start; border-top: 1px solid rgba(45,58,46,0.15); padding-top: 64px; }
.enquiry-agent { flex: 1; }
.agent-label { font-family: 'Montserrat', sans-serif; font-size: 9px; font-weight: 500; letter-spacing: 3px; text-transform: uppercase; color: #9EB18B; margin-bottom: 16px; }
.agent-name { font-family: 'Instrument Serif', serif; font-size: 36px; color: #2D3A2E; margin: 0 0 16px; font-weight: 400; }
.agent-contact { font-family: 'Inter', sans-serif; font-size: 16px; line-height: 1.6; color: #18251A; font-weight: 300; }
.enquiry-actions { flex: 1; max-width: 500px; }
.action-heading { font-family: 'Instrument Serif', serif; font-size: 40px; color: #2D3A2E; margin: 0 0 16px; font-weight: 400; }
.action-desc { font-family: 'Inter', sans-serif; font-size: 16px; line-height: 1.6; color: rgba(24,37,26,0.7); font-weight: 300; margin-bottom: 40px; }
.action-buttons { display: flex; gap: 24px; }
.btn-enquire { font-family: 'Montserrat', sans-serif; font-size: 10px; font-weight: 500; letter-spacing: 3px; text-transform: uppercase; color: #FFF5CA; background: #2D3A2E; border: 1px solid #2D3A2E; padding: 20px 40px; transition: all 0.4s; }
.btn-enquire:hover { background: #9EB18B; color: #2D3A2E; border-color: #9EB18B; }
.btn-whatsapp { font-family: 'Montserrat', sans-serif; font-size: 10px; font-weight: 500; letter-spacing: 3px; text-transform: uppercase; color: #2D3A2E; background: transparent; border: 1px solid rgba(45,58,46,0.2); padding: 20px 40px; transition: all 0.4s; }
.btn-whatsapp:hover { border-color: #2D3A2E; }

@media (max-width: 1024px) {
  .property-details-split, .hood-inner { flex-direction: column; gap: 80px; }
  .editorial-spread { flex-direction: column; }
  .prop-specs-col { width: 100%; flex: auto; }
  .enquiry-inner { flex-direction: column; gap: 64px; }
}
"""

# Replace old listings grid CSS with new detail layout CSS
content = re.sub(r'/\* LISTINGS GRID \*/(.*?)/\* FOOTER \*/', new_css + '\n\n/* FOOTER */', content, flags=re.DOTALL)

# Adjust Nav to stay transparent at top to match dark theme switch (or actually, in this layout the top is bright #FFF5CA, so nav text needs to be dark)
content = re.sub(r'\.nav-links li a \{ font-family: \'Montserrat\', sans-serif; font-size: 9px; font-weight: 400; color: #FFF5CA;', 
                 r'.nav-links li a { font-family: \'Montserrat\', sans-serif; font-size: 9px; font-weight: 500; color: #2D3A2E;', content)
content = re.sub(r'\.nav-logo \{ font-family: \'Instrument Serif\', serif; font-size: 14px; color: #FFF5CA;', 
                 r'.nav-logo { font-family: \'Instrument Serif\', serif; font-size: 14px; color: #2D3A2E;', content)
content = re.sub(r'\.hamburger span \{ width: 20px; height: 1.5px; background: #FFF5CA;', 
                 r'.hamburger span { width: 20px; height: 1.5px; background: #2D3A2E;', content)

# But on scrolled, we made it dark green, so text becomes bright.
content = re.sub(r'\.nav\.scrolled \.nav-links li a \{ color: #FFF5CA; \}', 
                 r'', content) # this doesn't exist yet but let's just make sure
content = content.replace('.nav.scrolled { background: rgba(45,58,46,0.95);', 
                          '.nav.scrolled { background: rgba(45,58,46,0.95);\n}\n.nav.scrolled .nav-logo, .nav.scrolled .nav-links li a { color: #FFF5CA!important; }\n.nav.scrolled .nav-cta { color: #FFF5CA; border-color: #FFF5CA; }\n.nav.scrolled .hamburger span { background: #FFF5CA; }')


with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
