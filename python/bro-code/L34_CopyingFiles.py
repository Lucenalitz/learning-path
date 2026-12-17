# copyfile() = Copies contents of a file.
# copy() = copyfile() + Permission Mode + Destination can be a directory.
# copy2() = copy() + Copies Metadata (File's creation and modification times).

import shutil

shutil.copyfile("Test.txt","Copy.txt") # Source (src), Destination (dst)