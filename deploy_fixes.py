import os
import re

def apply_final_changes():
    # Final confirmed values
    correct_email = "theneighbourhoodcollective.in@gmail.com"
    old_email = "theneighbourhoocollective.in@gmail.com"
    
    correct_insta = "https://www.instagram.com/theneighbourhoodcollective.in/"
    old_insta_pattern = r"https://www.instagram.com/theneighbourhoodcollective\.\.in/?"
    
    substack_sub = "https://prxsann.substack.com/subscribe"
    wa_link = "https://wa.me/916263207457"
    
    # Specific message links
    wa_tnc_info = "https://wa.me/916263207457?text=Hi%2C%20I%27m%20interested%20in%20learning%20more%20about%20TNC"
    wa_property_inquiry = "https://wa.me/916263207457?text=Hi%2C%20I%27d%20like%20to%20inquire%20about%20this%20property"
    wa_apply_join = "https://wa.me/916263207457?text=Hi%2C%20I%27d%20like%20to%20apply%20to%20join%20The%20Collective%20directory"

    pages = [f for f in os.listdir(".") if f.endswith(".html")]
    
    for page in pages:
        with open(page, "r", encoding="utf-8") as f:
            content = f.read()
        
        # 1. Email Fix (Global)
        content = content.replace(old_email, correct_email)
        
        # 2. Instagram Fix (Global)
        content = re.sub(old_insta_pattern, correct_insta, content)
        
        # 3. Substack Subscribe (Newsletter / Get Notified)
        # Replacing common newsletter/subscribe buttons
        if page == "blog.html":
            # Replace form with a simple link or update form action? User asked for <a> redirect
            # But they also asked for Netlify forms if we use forms.
            # Let's replace the blog newsletter button with a direct link as requested.
            content = re.sub(r'<form class="newsletter-form".*?</form>', 
                            f'<div class="newsletter-form"><a href="{substack_sub}" target="_blank" class="newsletter-submit" style="display:inline-block; text-align:center; text-decoration:none;">Subscribe</a></div>', 
                            content, flags=re.DOTALL)
            content = content.replace('href="https://prxsann.substack.com"', f'href="{substack_sub}"')
            
        if page == "index.html":
            # Homepage "Get Notified" button
            content = content.replace('href="#contact" class="nav-cta" style="background: transparent; border: 1px solid #233D00; color: #233D00;">Get Notified</a>',
                                     f'href="{substack_sub}" target="_blank" class="nav-cta" style="background: transparent; border: 1px solid #233D00; color: #233D00;">Get Notified</a>')
            
            # Homepage Contact Section WhatsApp
            content = content.replace(f'href="{wa_link}" class="btn btn-primary">WhatsApp</a>',
                                     f'href="{wa_tnc_info}" class="btn btn-primary">WhatsApp</a>')
            
            # "Apply to Join"
            content = content.replace('href="index.html#contact" class="nav-cta" style="background: transparent; border: 1px solid #233D00; color: #233D00;">Apply to Join</a>',
                                     f'href="{wa_apply_join}" class="nav-cta" style="background: transparent; border: 1px solid #233D00; color: #233D00;">Apply to Join</a>')

        # 4. Listing Specific WhatsApp Inquiry
        if page in ["listing-1.html", "listing-2.html", "listing-3.html", "listing.html"]:
             content = content.replace(f'href="{wa_link}" class="btn-whatsapp">WhatsApp Us</a>',
                                      f'href="{wa_property_inquiry}" class="btn-whatsapp">WhatsApp Us</a>')

        # 5. Netlify Form Integration
        # Check if there is a form and add netlify attributes if it is a contact form
        if 'id="contactForm"' in content or '<form' in content:
            # Simple addition for any form found
            content = re.sub(r'<form([^>]*)>', r'<form\1 netlify>', content)
            # Ensure it has a name
            if 'name=' not in re.search(r'<form[^>]*>', content).group(0):
                content = re.sub(r'<form netlify([^>]*)>', r'<form name="contact" netlify\1>', content)

        # 6. Global WhatsApp Link Sanity (making sure all link to WA if they were WA)
        # No change needed since we are specific above.

        with open(page, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Updated {page}")

if __name__ == "__main__":
    apply_final_changes()
