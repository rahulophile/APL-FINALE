import glob
for f in glob.glob('app/agents/*.py'):
    with open(f, 'r') as file:
        c = file.read()
    c = c.replace('from google_adk import Agent', 'from google.adk import Agent')
    with open(f, 'w') as file:
        file.write(c)
