import os
import glob

html_files = glob.glob('*.html')
for file in html_files:
    if file == 'index.html':
        continue
    with open(file, 'r') as f:
        content = f.read()
    
    # Replace links
    content = content.replace('href="index.html#about"', 'href="about.html"')
    content = content.replace('href="index.html#who"', 'href="collective.html"')
    content = content.replace('href="#about"', 'href="about.html"')
    content = content.replace('href="#who"', 'href="collective.html"')
    content = content.replace('href="#contact"', 'href="index.html#contact"')
    content = content.replace('href="#properties"', 'href="index.html#properties"')

    # Fix any double index.html index.html#contact
    content = content.replace('href="index.htmlindex.html#contact"', 'href="index.html#contact"')
    content = content.replace('href="index.htmlindex.html#properties"', 'href="index.html#properties"')

    with open(file, 'w') as f:
        f.write(content)

print("Replacement complete.")
