import os

# print()

imports = set()

dirname = os.path.dirname(__file__)

files = []
os.chdir(dirname + '/../Source/')
for file in os.listdir('.'):
  if file.endswith('.cpp') or file.endswith('.h'):
    files.append(file)

for file in files:
  os.system('clang-format -style=file -i ' + file)
