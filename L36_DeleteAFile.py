import os
import shutil

Path = "Test.txt"

try:
     os.remove(Path)     # Delete a file
     os.rmdir(Path)      # Delete an empty directory
     shutil.rmtree(Path) # Delete a directory containing files (Dangerous)
except FileNotFoundError:
    print("That file was not found")
except PermissionError:
    print("You don't have permission to delete that")
except OSError:
    print("You can't delete that using that function")
else:
    print(Path + " was deleted")