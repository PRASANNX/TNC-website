import os
import re

def humanize_copy(directory):
    replacements = [
        (r'\bDelve into\b', 'Explore'),
        (r'\blandscape\b', 'market'),
        (r'\bLandscape\b', 'Market'),
        (r'\bLeverage\b', 'Use'),
        (r'\bleverage\b', 'use'),
        (r'\bElevate\b', 'Improve'),
        (r'\belevate\b', 'improve'),
        (r'\bElevated\b', 'Prime'),
        (r'\belevated\b', 'prime'),
        (r'\bStraightforward\b', 'Clear'),
        (r'\bstraightforward\b', 'clear'),
        (r'\bComprehensive\b', 'Complete'),
        (r'\bcomprehensive\b', 'complete'),
        (r'\bMultifaceted\b', 'Diverse'),
        (r'\bmultifaceted\b', 'diverse'),
        (r'\bRealm\b', 'World'),
        (r'\brealm\b', 'world'),
        (r'\bParadigm\b', 'Approach'),
        (r'\bparadigm\b', 'approach'),
        (r'\binnovative solutions\b', 'practical tools'),
        (r'\bIn today\'s world\b', 'Right now'),
        (r'\bin today\'s world\b', 'right now'),
        (r'\bIt\'s important to note\b', ''),
        (r'\bit\'s important to note\b', ''),
        (r'\bwholeheartedly\b', ''),
        (r'\bNavigate\b', 'Manage'),
        (r'\bnavigate\b', 'manage'),
        (r'\bNavigating\b', 'Handling'),
        (r'\bnavigating\b', 'handling'),
    ]
    
    for filename in os.listdir(directory):
        if filename.endswith('.html'):
            filepath = os.path.join(directory, filename)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            original_content = content
            for pattern, subst in replacements:
                safe_pattern = f'(?<![.-]){pattern}(?![.-])'
                content = re.sub(safe_pattern, subst, content)
            
            # Special case for "We believe" - if it appears > 1 time, remove extras
            matches = list(re.finditer(r'\bWe believe\b', content))
            if len(matches) > 1:
                # Keep the first one, replace others
                first = matches[0].end()
                rest = content[first:]
                rest = rest.replace('We believe ', '')
                rest = rest.replace('We believe', '')
                content = content[:first] + rest

            if content != original_content:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"Humanized {filename}")

if __name__ == "__main__":
    humanize_copy('.')
