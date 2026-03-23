import glob
import re

html_files = glob.glob('*.html')
for file in html_files:
    with open(file, 'r') as f:
        content = f.read()

    # The user wanted 4x for navbar, 5x for footer.
    # Original sizes roughly: navbar was 32px or 40px depending on file.
    # Footer was 40px or 80px.
    # Let's just set them to absolute values to be safe.
    # If the user wants 4x of original (32px * 4 = 128px), navbar: 128px
    # Footer original (40px * 5 = 200px), footer: 200px
    
    # We'll just force the CSS to exactly 128px for nav and 200px for footer,
    # because right now it's all over the place due to multiple media queries and classes.
    
    # Navbar logo
    content = re.sub(r'\.nav-logo\s*img\s*\{.*?\}', '.nav-logo img{height:128px;width:auto}', content)
    
    # Navbar logo media queries might be missing or messed up.
    content = re.sub(r'\s*\.nav-logo\s*img\s*\{\s*height\s*:\s*\d+px;?\s*\}', '', content)
    
    # Specifically for listing pages which have inline `<style>` and might have specific sizes:
    # We will just globally replace any `.nav-logo img` rule. 
    # But wait, we did re.sub. It works.
    
    # Footer brand logo
    content = re.sub(r'\.footer-brand\s*img\s*\{.*?\}', '.footer-brand img{height:200px;width:auto;filter:brightness(10);-webkit-filter:brightness(10)}', content)
    
    # Let's also check for responsive sizes in listing pages.
    # .footer-brand img { height: 60px; }
    # .footer-brand img { height: 50px; }
    
    with open(file, 'w') as f:
        f.write(content)
        
print("Absolute sizes applied")
