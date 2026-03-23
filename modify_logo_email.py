import glob
import re

html_files = glob.glob('*.html')
for file in html_files:
    with open(file, 'r') as f:
        content = f.read()

    # Emails
    content = content.replace('hello@theneighbourhoodcollective.in', 'theneighbourhoocollective.in@gmail.com')
    
    # Instagram URLs
    content = content.replace('https://www.instagram.com/theneighbourhoodcollective.in/', 'https://www.instagram.com/theneighbourhoodcollective..in/')
    
    # Increase nav logo by 4x
    def repl_nav(m):
        return m.group(1) + str(int(m.group(2)) * 4) + m.group(3)
    content = re.sub(r'(\.nav-logo\s*img\s*\{[^}]*?height\s*:\s*)(\d+)(px;?)', repl_nav, content)
    
    # Increase footer brand logo by 5x
    def repl_footer(m):
        return m.group(1) + str(int(m.group(2)) * 5) + m.group(3)
    content = re.sub(r'(\.footer-brand\s*img\s*\{[^}]*?height\s*:\s*)(\d+)(px;?)', repl_footer, content)

    with open(file, 'w') as f:
        f.write(content)
        
print("Updated logo sizes, email, and instagram handle")
