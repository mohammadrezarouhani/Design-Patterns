import os
import shutil
from pathlib import Path
from collections.abc import Iterable


def ignore_dirs(func):
    def wrapper(self, *args, **kwargs):
        if self.is_dir:
            return
        return func(self, *args, **kwargs)

    return wrapper


class Explorable(Iterable):
    def __init__(self, name, path, content=None, is_dirs=False):
        self.name = name
        self.path = path if path[-1] != "/" else path[0:-1]
        self.is_dir = is_dirs

        if not is_dirs:
            self.__content = self.__load_content(path, content)
        else:
            os.makedirs(path, exist_ok=True)

    @property
    @ignore_dirs
    def content(self):
        return self.__content

    @content.setter
    @ignore_dirs
    def content(self, value):
        self.__content = value
        with open(self.path) as f:
            f.write(value)

    def __load_content(self, path: str, content: str = None):
        if os.path.exists(path):
            with open(path, mode="r") as f:
                content = f.read()
            return content
        else:
            with open(path, mode="w") as f:
                content = f.write(content)
            return content

    def print_files(self, depth=0):
        print(" " * depth + self.name)

        if self.is_dir:
            for item in self.childs:
                item.print_files(depth + 1)

    def __str__(self):
        return super().__str__()


class File(Explorable):
    def __init__(self, name, path, content=None):
        super().__init__(name, path, content, False)

    def __iter__(self):
        return self


class Folder(Explorable):
    def __init__(self, name, path, content=None):
        self.childs = []
        super().__init__(name, path, content, True)

    def add(self, item: Explorable):
        if not os.path.exists(item.path):
            raise FileNotFoundError(f"{item.path} does not exist.")

        self.childs.append(item)
        target_name = item.path.split("/")[-1]
        new_path = self.path + "/" + target_name

        # move the item to parent path
        self.__move_replace(target_name, new_path)
        item.path = new_path

    def __move_replace(self, src, dst):
        if os.path.exists(dst):
            if os.path.isdir(dst):
                shutil.rmtree(dst)
            else:
                os.remove(dst)
        shutil.move(src, dst)

    def __iter__(self):
        for child in self.childs:
            yield child


if __name__ == "__main__":
    folder = Folder("my_folder", "./my_folder")
    file1 = File("file1.txt", "./file1.txt", "Content of file 1")
    file2 = File("file2.txt", "./file2.txt", "Content of file 2")
    file3 = File("file3.txt", "./file3.txt", "Content of file 3")
    file4 = File("file4.txt", "./file4.txt", "Content of file 4")
    folder2 = Folder("folder2", "./folder2")

    folder.add(file1)
    folder.add(file2)
    folder.add(folder2)
    folder2.add(file3)
    folder2.add(file4)

    folder.print_files()
