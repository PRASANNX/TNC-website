import glob
import re

html_files = glob.glob('*.html')
for file in html_files:
    with open(file, 'r') as f:
        content = f.read()
    
    # Check if there's a form action attribute to fix
    content = re.sub(r'<form class="contact-form">', '<form class="contact-form" action="https://formspree.io/f/YOUR_FORM_ID_HERE" method="POST">', content)

    with open(file, 'w') as f:
        f.write(content)
        
print("Forms fixed")
