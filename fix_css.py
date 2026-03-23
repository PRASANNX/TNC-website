import re

files = ['listing-1.html', 'listing-2.html', 'listing-3.html']

for file in files:
    with open(file, 'r') as f:
        content = f.read()

    # The CSS block has a broken closing bracket for .nav.scrolled
    # Let's fix it by completely replacing the block
    broken_css = """
.nav.scrolled { background: rgba(45,58,46,0.95);
backdrop-filter: blur(20px); -webkit-backdrop-filter: blur(20px); border-bottom: 1px solid rgba(35,61,0,0.08); }
.nav.scrolled .nav-logo, .nav.scrolled .nav-links li a { color: #FFF5CA!important; }
.nav.scrolled .nav-cta { color: #FFF5CA; border-color: #FFF5CA; }
.nav.scrolled .hamburger span { background: #FFF5CA; } backdrop-filter: blur(20px); -webkit-backdrop-filter: blur(20px); border-bottom: 1px solid rgba(35,61,0,0.08); }
"""

    fixed_css = """
.nav.scrolled { 
    background: rgba(45,58,46,0.95);
    backdrop-filter: blur(20px); 
    -webkit-backdrop-filter: blur(20px); 
    border-bottom: 1px solid rgba(35,61,0,0.08); 
}
.nav.scrolled .nav-logo, .nav.scrolled .nav-links li a { color: #FFF5CA!important; }
.nav.scrolled .nav-cta { color: #FFF5CA; border-color: #FFF5CA; }
.nav.scrolled .hamburger span { background: #FFF5CA; }
"""
    
    # We may need to use regex to find the .nav.scrolled block since the previous replace mangled it
    content = re.sub(r'\.nav\.scrolled \{ background: rgba\(45,58,46,0\.95\);[\s\S]*?\} backdrop-filter: blur\(20px\); -webkit-backdrop-filter: blur\(20px\); border-bottom: 1px solid rgba\(35,61,0,0\.08\); \}', fixed_css, content)


    with open(file, 'w') as f:
        f.write(content)

print("CSS Fixed")
