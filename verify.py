import os
import glob

def check_files():
    html_files = glob.glob('*.html')
    print(f"Total HTML files: {len(html_files)}")
    print(html_files)
    
check_files()
