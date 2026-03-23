import glob
import re

html_files = glob.glob('*.html')
for file in html_files:
    with open(file, 'r') as f:
        content = f.read()

    # Find the target string and replace it
    target = '<li><a href="for-investors.html">For Investors</a></li>'
    replacement = '<li><a href="for-investors.html">For Investors</a></li>\n            <li><a href="advertise.html">Advertise</a></li>'
    
    # We also want to add it to about.html and collective.html navigation?
    # The prompt: "If nav becomes crowded, add it only in footer and collective/about pages for now."
    # Wait, the main top navigation might be too crowded. Adding it to footer is done.
    
    if target in content and '<li><a href="advertise.html">Advertise</a></li>' not in content:
        content = content.replace(target, replacement)
        with open(file, 'w') as f:
            f.write(content)
            
print("Advertise injected")
