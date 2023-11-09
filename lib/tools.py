
class binary():
    def write(data, path):
        with open(path, "wb") as f:
            f.write(data)
        f.close()

    def read(path):
        with open(path, "rb") as f:
            data = f.read()
        f.close()
        return(data)
