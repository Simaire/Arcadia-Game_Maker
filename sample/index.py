import os
import shutil

path = os.path.dirname(__file__)

gamelunch = "sample"
gamefile =  "sample"

class tool():
    def write(rpath, data):
        with open(path+rpath, "wb") as f:
            f.write(bytearray(data))
        f.close()

def install():

    tool.write("/lunch.py",gamelunch)
    tool.write("/File.tar",gamefile)
    shutil.unpack_archive(path+"/File.tar", path+"/File", "tar")
    os.remove(path+"/File.tar")
