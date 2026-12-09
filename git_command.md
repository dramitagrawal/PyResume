cd D:\conda\PyResume

git init
git branch -M main

# If GitHub already created a .gitignore / LICENSE, pull them first:
# git remote add origin https://github.com/dramitagrawal/PyResume.git
# git pull origin main --allow-unrelated-histories

git add .
git status          # check nothing personal is staged
git commit -m "Initial release: PyResume v1.0 – standalone resume maker & document organizer"

git remote add origin https://github.com/dramitagrawal/PyResume.git
git push -u origin main