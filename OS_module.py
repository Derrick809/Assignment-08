import os

print("------ Basic Information ------")

# getcwd(): Get the current working directory (where the program is running)
print("Current directory:", os.getcwd())

# name: Shows which operating system you are using
print("OS name:", os.name)   # Example: 'posix' for Mac/Linux, 'nt' for Windows


print("\n------ Working with directories (folders) ------")

# listdir(): List all files/folders in the current directory
print("Files in current directory:", os.listdir())

# mkdir(): Create a new folder
os.mkdir("test_folder")
print("Created folder: test_folder")

# rmdir(): Remove a folder (only if empty)
os.rmdir("test_folder")
print("Removed folder: test_folder")

# makedirs(): Create nested folders (folders inside folders)
os.makedirs("main_folder/sub_folder")
print("Created nested folders: main_folder/sub_folder")

# removedirs(): Remove nested folders
os.removedirs("main_folder/sub_folder")
print("Removed nested folders: main_folder/sub_folder")


print("\n------ Working with files ------")

# rename(): Rename a file (first create a file to test)
with open("old_name.txt", "w") as f:
    f.write("Hello OS module!")

os.rename("old_name.txt", "new_name.txt")
print("Renamed old_name.txt → new_name.txt")

# remove(): Delete a file
os.remove("new_name.txt")
print("Deleted new_name.txt")


print("\n------ Path operations ------")

# path.exists(): Check if a file/folder exists
print("Does 'new_name.txt' exist?", os.path.exists("new_name.txt"))

# path.join(): Join folder and file name into one path
print("Joining path:", os.path.join("folder", "file.txt"))

# path.basename(): Get the file name from a path
print("Basename of /home/user/file.txt:", os.path.basename("/home/user/file.txt"))

# path.dirname(): Get the folder name from a path
print("Dirname of /home/user/file.txt:", os.path.dirname("/home/user/file.txt"))

# path.split(): Split path into (folder, file)
print("Split path:", os.path.split("/home/user/file.txt"))

# path.splitext(): Split file name and extension
print("Split file extension:", os.path.splitext("notes.txt"))


print("\n------ System commands ------")

# system(): Run a system command (Example: print current directory)
os.system("pwd")   # Works on Mac/Linux
# os.system("dir")   # Use this on Windows