import os
import re

def final_prelaunch_cleanup():
    target_dir = "."
    files = [f for f in os.listdir(target_dir) if f.endswith(".html")]

    # Pre-filled WhatsApp links
    wa_tnc_info = "https://wa.me/916263207457?text=Hi%2C%20I%27m%20interested%20in%20learning%20more%20about%20TNC"
    wa_apply_join = "https://wa.me/916263207457?text=Hi%2C%20I%27d%20like%20to%20apply%20to%20join%20The%20Collective%20directory"
    wa_get_notified = "https://wa.me/916263207457?text=Hi%2C%20I%27d%20like%20to%20be%20notified%20when%20properties%20are%20listed"
    
    # Correct Instagram and Email
    correct_insta = "https://www.instagram.com/theneighbourhoodcollective.in/"
    correct_email = "theneighbourhoodcollective.in@gmail.com"

    for filename in files:
        filepath = os.path.join(target_dir, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        # 1. Remove Blog from Navigation (Desktop)
        content = re.sub(r'<li><a href="blog.html">Blog</a></li>', '', content)
        # Remove Blog from Mobile Menu
        content = re.sub(r'<a href="blog.html" onclick="toggleMenu\(\)">Blog</a>', '', content)
        
        # 2. Remove Substack from Footer
        content = re.sub(r'<li><a href="https://prxsann\.substack\.com">Substack</a></li>', '', content)
        content = re.sub(r'<a href="https://prxsann\.substack\.com">Substack</a>', '', content)

        # 3. Remove Blog Preview from index.html
        if filename == "index.html":
            # Identify the journal-preview section
            content = re.sub(r'<!-- JOURNAL PREVIEW -->.*?<!-- TESTIMONIAL -->', '<!-- TESTIMONIAL -->', content, flags=re.DOTALL)
            
            # WhatsApp Pre-filled - Homepage Contact Section
            # Specifically the one with btn btn-primary
            content = re.sub(r'href="https://wa\.me/916263207457[^"]*" class="btn btn-primary">WhatsApp</a>', 
                             f'href="{wa_tnc_info}" class="btn btn-primary">WhatsApp</a>', content)
            
            # WhatsApp Pre-filled - Get Notified
            content = re.sub(r'href="https://prxsann\.substack\.com/subscribe" target="_blank" class="nav-cta" style="background: transparent; border: 1px solid #233D00; color: #233D00;">Get Notified</a>',
                             f'href="{wa_get_notified}" class="nav-cta" style="background: transparent; border: 1px solid #233D00; color: #233D00;">Get Notified</a>', content)

            # WhatsApp Pre-filled - Apply to Join (index.html)
            content = re.sub(r'href="https://wa\.me/916263207457[^"]*" class="nav-cta" style="background: transparent; border: 1px solid #233D00; color: #233D00;">Apply to Join</a>',
                             f'href="{wa_apply_join}" class="nav-cta" style="background: transparent; border: 1px solid #233D00; color: #233D00;">Apply to Join</a>', content)

        # 4. Remove broken favicon link
        content = re.sub(r'<link rel="icon" type="image/png" href="favicon.png">', '', content)

        # 5. Fix Email Typo (Global)
        content = content.replace("theneighbourhoocollective.in@gmail.com", correct_email)
        
        # 6. Instagram Link (Global)
        # Fix double dot and ensure it's the correct one
        content = re.sub(r'https://www\.instagram\.com/theneighbourhoodcollective\.\.in/', correct_insta, content)
        content = re.sub(r'https://www\.instagram\.com/theneighbourhoodcollective\.in/', correct_insta, content)
        content = content.replace('instagram.com/theneighbourhoodcollective..in/', 'www.instagram.com/theneighbourhoodcollective.in/') # Backup

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Processed: {filename}")

if __name__ == "__main__":
    final_prelaunch_cleanup()
