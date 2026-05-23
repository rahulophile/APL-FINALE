import glob
import re

for f in glob.glob('app/agents/*.py'):
    with open(f, 'r') as file:
        c = file.read()
    
    c = c.replace('instructions=', 'instruction=')
    
    def repl(m):
        raw_name = m.group(1)
        clean = raw_name.lower().replace(' ', '_')
        return f'name="{clean}"'
        
    c = re.sub(r'name="([^"]+)"', repl, c)
    with open(f, 'w') as file:
        file.write(c)
