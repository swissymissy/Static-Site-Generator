
from blockfunctions import *
import os
import shutil
from generate_page import generate_page, generate_pages_recursive

# copy the files from the static folder to public folder
def copy_static(source, destination):
    # check if path exist
    if not os.path.exists(source):
        raise Exception("Invalid source path")
    if os.path.exists(destination):
        shutil.rmtree(destination) # delete the current destination folder
    if not os.path.exists(destination): # if the folder does not exist, create new one
        os.mkdir(destination) # pass the path of destination to create a new one

    source_items = os.listdir(source) # list all items in source folder
    for item in source_items:
        source_item_path = os.path.join(source, item) # build address/path of the item in source folder
        dest_item_path = os.path.join(destination,item) # build path of item in destination folder

        # if it is a file, copy full path to destination folder.
        if os.path.isfile(source_item_path):
            shutil.copy(source_item_path, dest_item_path) 
        else:
            # it is a directory
            # make recursive call to check the directory
            copy_static(source_item_path, dest_item_path)



def main():
    destination = "public"
    source = "static"

    # copy files/directories from source to dest
    copy_static(source, destination)

    # # generate page from source path to destination path, using the provided template
    # generate_page("content/index.md", "template.html", "public/index.html")
    # generate_page("content/blog/glorfindel/index.md", "template.html", "public/blog/glorfindel/index.html")
    # generate_page("content/blog/majesty/index.md", "template.html", "public/blog/majesty/index.html")
    # generate_page("content/blog/tom/index.md", "template.html", "public/blog/tom/index.html")
    # generate_page("content/contact/index.md", "template.html", "public/contact/index.html")

    generate_pages_recursive("content/", "template.html" , "public/")

if __name__ == "__main__":
    main()