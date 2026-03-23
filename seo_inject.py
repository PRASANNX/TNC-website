import glob

# Meta tags block
meta_tags = """
<!-- SEO & Open Graph Tags -->
<meta name="description" content="The Neighbourhood Collective is reimagining real estate in Indore with a curated, editorial, and calm approach to property transactions.">
<meta property="og:title" content="The Neighbourhood Collective — Editorial Real Estate in Indore">
<meta property="og:description" content="Structured, calm, and respectful property transactions for buyers, designers, and developers.">
<meta property="og:image" content="https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?q=80&w=2075&auto=format&fit=crop">
<meta property="og:type" content="website">
<link rel="icon" type="image/png" href="favicon.png">
"""

html_files = glob.glob('*.html')
for file in html_files:
    with open(file, 'r') as f:
        content = f.read()
    
    # Check if we already injected them (prevent duplicates)
    if "<!-- SEO & Open Graph Tags -->" not in content:
        # Use simple hack: replace <head> with <head> + tags
        content = content.replace('<head>', '<head>\n' + meta_tags)
        
        with open(file, 'w') as f:
            f.write(content)
            
print("SEO injection complete.")
