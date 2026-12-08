from PIL import Image
from os import path, makedirs as makedir, listdir as ls, getcwd, name

RGB = (lambda x : "#{}{}{}".format(* list(map( (lambda y : f"{y:{'0'}>2X}"), x)) ))
SIZE = (320, 222)
NUMWORKS_CHARACTERS_LIMIT = 43007
REGISTERED_IMAGE_EXTENSIONS = [i for i in Image.registered_extensions() if i.startswith(".")]
INPUT = True
PATH = getcwd() + "\\"
DEBUG = 1

py_exe = type("py_exe", (), {"__init__" : (lambda self, path="" : [setattr(self, "path", path), None][-1])})()

def makeTestFile():
    test_fileName = "test.py"
    code = fr'''from sys import argv
if argv[-1].lower() == "exec":
    print("=== testing ===")
    print(fr"test 1 :  {venv_dir}")
    from os import listdir as ls
    remove = ["MAIN.py", "test.py", "venv"]
    for file in ls(r"{venv_dir}"):
        if file not in remove:
            with open(r"{venv_dir}"+file, "r") as f:
                exec(f.read())
else:
    from subprocess import run
    python_exe = r"{py_exe.path}"
    print("=== relaunching ===")
    run([python_exe, __file__, "exec"])
    '''
    if name == "posix":
        code = code.replace("\\", "/")
    write_dire(test_fileName, code)
    print(f"Test file made ({test_fileName})")

def makeVenv():
        from venv import create
        if not path.exists(venv_dir):
            print("=== Creating venv ===")
            create(venv_dir, with_pip=True)
            print("=== Environment created ===")

def get_python_exe():
    if path.exists(fr"{venv_dir}\lib"):
        from subprocess import run
        match name:
            case "nt":
                venv_python_exe = fr"{venv_dir}\Scripts\python.exe"
            case "posix":
                venv_python_exe = fr"{venv_dir}/bin/python"
            case _:
                raise ValueError("!== THE FUCK ARE YOU USING? (neither windows or linux) ==!")
        return venv_python_exe

def installModule(module="kandinsky"):
        from subprocess import run
        py_exe.path = get_python_exe()
        print("[== installing module ==]")
        run([
            py_exe.path, "-m", "pip", *["-q"]*3, "install", module
        ], check=True)
        print("[== module(s) installed ==]")
        

def makeTest():
    makeVenv()
    installModule()
    makeTestFile()

def write(file:str, data:str):
    try:
        with open(file, "w") as f: f.write(data)
    except FileNotFoundError:
        with open(file, "x") as f: f.write(data)

def write_main(file:str, n):
    string = ""
    for i in range(n):
        string += f"__import__('_{i}')\n"
    write_dire(file, string)

def write_dire(file:str, data:str):
    output_dir_path = directory+file
    if path.exists(directory): write(output_dir_path, data)
    else:
        makedir(directory)
        write(output_dir_path, data)

def make_importsMain():
    return "\n".join([f"__import__('{i}')" for i in range((SIZE[0]*SIZE[1]))])

def verify(img: Image):
    try:
        img.verify()
        return True
    except: return False

def imageToRGB(img: Image):
    if img.mode != "RGB":
        return img.convert("RGB")
    return img

def getImage(file):
    try:
        if not file:
            raise FileNotFoundError("File was not found")
        with Image.open(file) as imgO:
            img = imgO.copy()
        if verify(img):
            img = imageToRGB(img)
            img = img.rotate(90)
            if img.size != SIZE:
                img = img.resize(tuple(reversed(SIZE)), Image.Resampling.LANCZOS)
            return img

    except:
        print("error, blank image used instead")
    return Image.new(mode="RGB", size=SIZE, color=(0,0,0))

def menu():
    if INPUT:
        print(f"image possible : {", ".join([i for i in ls() if i != path.basename(__file__) and path.splitext(i)[-1] in REGISTERED_IMAGE_EXTENSIONS])}")
        file = (lambda i=input("image (current directory) : "): i if path.exists(i) else "")()
    else: file = ""
    data: Image.Image = getImage(file)
    return [RGB(i) for i in list(data.getdata())] # noqa fucking excepted type

def makeInstructionList():
    c = menu()
    index = 0

    instructions = []
    for x in range(SIZE[0]):
        for y in range(SIZE[1]):
            instructions += [f"s({x},{y},'{c[index]}');"]
            index += 1
    return instructions

def main():
    instructions = makeInstructionList()

    first_instruction = "from kandinsky import set_pixel as s;"
    i = 0
    j = 0
    k = 0
    while 1:
        string = first_instruction
        for instruction in instructions[i:]:
            j +=1
            if len( string+instruction) > NUMWORKS_CHARACTERS_LIMIT:
                write_dire(f"_{k}.py", string); k+=1
                break
            string += instruction
            i+=1
        else:
            k += 1
            write_dire(f"_{k}.py", string)
            write_main("MAIN.py", k)
            break

    if DEBUG:
        print("[== making test file ==]")
        makeTest()

if __name__ == "__main__":
    directory = PATH + "output\\"
    venv_dir = directory + "venv\\"
    print(directory, venv_dir)
    main()
    print("=== finished ===")
