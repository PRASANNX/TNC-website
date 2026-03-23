import os
import re

def find_large_font_sizes(directory):
    results = []
    # Pattern to find font-size: XXpx or font-size: XXvw
    pattern = re.compile(r'font-size:\s*(\d+)(px|vw)')
    
    for filename in os.listdir(directory):
        if filename.endswith('.html'):
            filepath = os.path.join(directory, filename)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
                
            matches = pattern.finditer(content)
            for match in matches:
                size = int(match.group(1))
                unit = match.group(2)
                # Flag anything > 40px as potentially problematic for mobile
                if size > 40 or (unit == 'vw' and size > 10):
                    # Get some context
                    start = max(0, match.start() - 50)
                    end = min(len(content), match.end() + 50)
                    context = content[start:end].replace('\n', ' ').strip()
                    results.append(f"{filename}: {match.group(0)} | Context: ...{context}...")
                    
    return results

if __name__ == "__main__":
    large_sizes = find_large_font_sizes('.')
    for res in large_sizes:
        print(res)
