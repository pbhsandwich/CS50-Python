class Jar:
    def __init__(self, capacity = 12, size):
        #self.capacity = 12
        self.size = 0


    def __str__(self):
        # should return a str with n cookie emojis 🍪
        return f"jar has {n} cookies"


    def deposit(self, n):
        ...
        # should add n cookies to the cookie jar. If ading that many would
        # exceed the cookie jar's capacity, deposit should instead raise a
        # ValueError



    def withdraw(self, n):
        ...
        # should remove n cookies from the cookie jar. If there aren't that
        # many cookies in the cookie jar, though, withdraw should instead
        # raise a ValueError

    @property
    def capacity(self):
        ...
        # Should return the cookie jar's capacity


    @property
    def size(self):
        ...
        # should return the number of cookies actually in the cookie jar, initially 0


def main():
    ...


if __name__ == "__main__":
    main()
