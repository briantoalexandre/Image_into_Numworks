from PIL import Image
from os import path, makedirs as makedir, listdir as ls

RGB = (lambda x : "#{}{}{}".format(* list(map( (lambda y : f"{y:{'0'}>2X}"), x)) ))
SIZE = (320, 222)
NUMWORKS_CHARACTERS_LIMIT = 43007
REGISTERED_IMAGE_EXTENSIONS = [i for i in Image.registered_extensions() if i.startswith(".")]
INPUT = False
DEBUG = 0

def makeTestFile():
    name = "test.py"
    code = r'''if argv[-1].lower() == "exec":
    print("=== testing ===")
    from os import listdir as ls
    remove = ["MAIN.py", "test.py", "venv"]
    for file in ls():
        if file not in remove:
            with open(file, "r") as f:
                exec(f.read())
else:
    from subprocess import run
    from os import path
    def get_python_exe():
        venv_dir = "venv"
        if path.exists(fr"{venv_dir}\Lib\site-packages"):
            from os import name
            from subprocess import run
            match name:
                case "nt":
                    venv_python_exe = fr"{venv_dir}\Scripts\python.exe"
                case "linux":
                    venv_python_exe = fr"{venv_dir}/bin/python"
                case _:
                    raise ValueError("=== HELP ME!!! ===")
            return venv_python_exe
    python_exe = get_python_exe()
    print("=== relaunching ===")
    run([python_exe, __file__, "exec"])
    '''
    write_dire(name, code)
    print(f"Test file made ({name})")

def makeVenv():
        from venv import create
        if not path.exists(venv_dir):
            print("=== Creating venv ===")
            create(venv_dir, with_pip=True)
            print("=== Environment created ===")

def get_python_exe():
    if path.exists(fr"{venv_dir}\Lib\site-packages"):
        from os import name
        from subprocess import run
        match name:
            case "nt":
                venv_python_exe = fr"{venv_dir}\Scripts\python.exe"
            case "linux":
                venv_python_exe = fr"{venv_dir}/bin/python"
            case _:
                raise ValueError("!== THE FUCK ARE YOU USING? (neither windows or linux) ==!")
        return venv_python_exe

def installModule(module="kandinsky"):
        from subprocess import run
        python_executable = get_python_exe()
        print("[== installing module ==]")
        run([
            python_executable, "-m", "pip", *["-q"]*3, "install", module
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
    PATH = directory+file
    if path.exists(directory): write(PATH, data)
    else:
        makedir(directory)
        write(PATH, data)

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
    if not INPUT:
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
    directory = "output/"
    venv_dir = directory + "venv"
    main()
    print("=== finished ===")
