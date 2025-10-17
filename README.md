### This site use GitHub Page to host. Make sure to upload the folder to Github
To create a new site:
1. Create a folder for new Website (example : MyPage)
2. do `rsync -a --exclude='.git' ~/Static-Site-Generator/ ~/My-Page/` to copy everything but .git
3. Folder MyPage should have the generator now.
4. Change repo name in build.sh to your repo name on Github
5. Feel free to modify anything in content/. This is where the content for your page is.
6. Feel free to modify anything in static/. This folder stores css files (style for page) and images
7. template.html is a HTML template, feel free to change template to something that you want to use for your page
