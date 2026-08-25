import os
import argparse 
import colorama


colorama.init(autoreset=True)
def print_tree(path,indent=""):
    for item in os.listdir(path):
        full_path= os.path.join(path,item)
        if os.path.isdir(full_path):
            print(indent + "+ " + colorama.Fore.YELLOW + item)
            print_tree(full_path,indent+"   | ")
        else:
            print(indent+colorama.Fore.CYAN+item)
def main():
    parser = argparse.ArgumentParser(prog="anomalyroot",description="AnomalyRoot - Python project analyzer")
    parser.add_argument("path",help="Analyze this project path. CYAN=File , Yellow=Folder")
    args=parser.parse_args()

    print("-"+ os.path.basename(os.path.abspath(args.path)))
    print_tree(args.path)

if __name__ == "__main__":
    main()
