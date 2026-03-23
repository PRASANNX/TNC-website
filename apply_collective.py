import re

filepath = '/Users/prasannxabhi/Desktop/Untitled folder/collective.html'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Refine Directory Layout
dir_hero_css = """/* PAGE HERO */
.page-hero{padding:200px 100px 140px;text-align:left;background:#2D3A2E;position:relative;border-bottom:none;margin-top:80px;display:flex;flex-direction:column;justify-content:flex-end;min-height:50vh;}
.page-hero-label{font-family:'Montserrat',sans-serif;font-size:10px;font-weight:500;letter-spacing:5px;color:#9EB18B;text-transform:uppercase;margin-bottom:24px;}
.page-hero-title{font-family:'Instrument Serif',serif;font-size:110px;font-weight:400;color:#FFF5CA;margin:0;line-height:0.95;letter-spacing:-1px;}
.page-hero-subtitle{font-family:'Inter',sans-serif;font-size:24px;font-weight:300;color:#9EB18B;margin-top:32px;max-width:700px;}"""
content = re.sub(r'/\* PAGE HERO \*/(.*?)/\* INTRO \*/', dir_hero_css + '\n\n/* INTRO */', content, flags=re.DOTALL)

# Nav fixes
content = re.sub(r'\.nav-logo\{font-family:\'Instrument Serif\',serif;font-size:16px;color:#233D00;letter-spacing:3px;font-weight:500;text-decoration:none;transition:color 0.4s\}', 
                 ".nav-logo{font-family:'Instrument Serif',serif;font-size:16px;color:#FFF5CA;letter-spacing:3px;font-weight:500;text-decoration:none;transition:color 0.4s}", content)
content = re.sub(r'\.nav\{(.*?)\}background:rgba\(45,58,46,0.97\);(.*?)\}', 
                 r".nav{\1}background:transparent;\2}\n.nav.scrolled{background:rgba(45,58,46,0.95);backdrop-filter:blur(20px);-webkit-backdrop-filter:blur(20px);border-bottom:1px solid rgba(35,61,0,0.08);}", content)


dir_grid_css = """/* DIRECTORY GRID */
.directory{padding:200px 100px;background:#FFF5CA;}
.dir-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:100px 64px;}
.dir-card{text-align:left;cursor:pointer;}
.dir-card:nth-child(3n+2){margin-top:120px;}
.dir-card:nth-child(3n+3){margin-top:60px;}
.dir-photo{width:100%;aspect-ratio:3/4;overflow:hidden;background:#e0d9ce;margin-bottom:32px;transition:transform 0.6s ease;}
.dir-photo img{width:100%;height:100%;object-fit:cover;transition:transform 1s ease;filter:sepia(0.3) grayscale(0.2);}
.dir-card:hover .dir-photo img{transform:scale(1.05);filter:sepia(0) grayscale(0);}
.dir-name{font-family:'Instrument Serif',serif;font-size:40px;color:#2D3A2E;margin-bottom:12px;line-height:1.1;}
.dir-type{font-family:'Montserrat',sans-serif;font-size:9px;font-weight:500;letter-spacing:4px;color:#9EB18B;text-transform:uppercase;margin-bottom:16px;}
.dir-desc{font-family:'Inter',sans-serif;font-size:16px;color:#18251A;opacity:0.7;font-weight:300;line-height:1.6;}"""
content = re.sub(r'/\* DIRECTORY GRID \*/(.*?)/\* JOIN \*/', dir_grid_css + '\n\n/* JOIN */', content, flags=re.DOTALL)


join_css = """/* JOIN */
.join-cta{background:#2D3A2E;padding:200px 100px;text-align:center;}
.join-title{font-family:'Instrument Serif',serif;font-size:80px;color:#FFF5CA;font-weight:400;line-height:1;margin-bottom:24px;}
.join-text{font-family:'Inter',sans-serif;font-size:20px;color:#9EB18B;font-weight:300;max-width:600px;margin:0 auto 48px;}
.btn-join{display:inline-block;font-family:'Montserrat',sans-serif;font-size:10px;font-weight:500;letter-spacing:4px;text-transform:uppercase;background:transparent;color:#FFF5CA;border:1px solid #FFF5CA;padding:20px 48px;transition:all 0.4s;}
.btn-join:hover{background:#FFF5CA;color:#2D3A2E;}"""
content = re.sub(r'/\* JOIN \*/(.*?)/\* FOOTER \*/', join_css + '\n\n/* FOOTER */', content, flags=re.DOTALL)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
