import os
import re

def patch_responsive_styles(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Define the updated responsive block
    responsive_css = """
/* Responsive Typography & Layout Patch */
@media (max-width: 1024px) {
    .page-hero-title, .teaser-title, .hero-headline, .blog-hero-title, .hl-word { font-size: clamp(40px, 8vw, 90px) !important; }
}
@media (max-width: 768px) {
    .page-hero-title, .teaser-title, .hero-headline, .blog-hero-title, .featured-title, .hl-word { font-size: clamp(32px, 10vw, 48px) !important; line-height: 1.1 !important; }
    .page-hero-subtitle, .teaser-subtitle, .blog-hero-subtitle, .hero-sub { font-size: 18px !important; }
    
    /* Grid Resets */
    .specs-grid, .directory-grid, .values-grid, .gallery-grid, .prop-grid, .blog-grid, .journal-grid, .reach-grid { 
        grid-template-columns: 1fr !important; gap: 40px !important; 
    }
    
    /* Manual Grid Patch (for un-classed grids) */
    div[style*="display: grid"] { grid-template-columns: 1fr !important; gap: 32px !important; }
    
    .feat-item { flex-direction: column !important; gap: 16px !important; }
    .feat-name, .feat-desc { width: 100% !important; font-size: 24px !important; }
    .feat-desc { font-size: 16px !important; }
    .who-list-item { flex-direction: column !important; align-items: flex-start !important; }
    .who-list-title { width: 100% !important; font-size: 32px !important; margin-bottom: 12px !important; }
    .who-list-desc { width: 100% !important; }
    .member-tile { padding: 24px !important; }
    .journal-title { font-size: 28px !important; }
    
    /* Centering Overrides for Index Hero if needed */
    .hero { padding: 80px 24px !important; }
}
@media (max-width: 480px) {
    .page-hero-title, .teaser-title, .hero-headline, .blog-hero-title, .hl-word { font-size: 32px !important; }
    .page-hero-subtitle, .hero-sub { font-size: 16px !important; }
    .label { font-size: 9px !important; letter-spacing: 2px !important; }
}
"""

    if '</style>' in content:
        # Check if already patched, if so, replace the old patch
        patch_marker = '/* Responsive Typography & Layout Patch */'
        if patch_marker in content:
            # Find the start and end of the patch
            start_idx = content.find(patch_marker)
            # Find the next </style> after the patch
            end_tag_idx = content.find('</style>', start_idx)
            # Replace everything from marker to before </style>
            content = content[:start_idx] + responsive_css + '\n' + content[end_tag_idx:]
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Updated patch in {filepath}")
        else:
            new_content = content.replace('</style>', responsive_css + '\n</style>')
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Patched {filepath}")
    else:
        print(f"Skipping {filepath} (no </style> tag found)")

def main():
    pages = [
        'index.html', 'about.html', 'collective.html', 'listings.html', 
        'blog.html', 'contact.html', 'for-buyers.html', 'for-designers.html', 
        'for-developers.html', 'for-enthusiasts.html', 'for-investors.html', 
        'advertise.html', 'privacy.html', 'listing-1.html', 'listing-2.html', 'listing-3.html'
    ]
    for page in pages:
        if os.path.exists(page):
            patch_responsive_styles(page)

if __name__ == "__main__":
    main()
