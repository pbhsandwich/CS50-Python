def main():
    hello("world")
    goodbye("world")

def hello(name):
    print(f"hello, {name}")

def goodbye(name):
    print(f"goodbye, {name}")

# this makes it only run main if the file ran in the command line is sayings.py
if __name__ == "__main__":
    main()
