from greetings import greet, shout


def test_greet():
    assert greet("Ada") == "Hello, Ada!"


def test_shout():
    assert shout("go team") == "GO TEAM!"


if __name__ == "__main__":
    test_greet()
    test_shout()
    print("All tests passed.")
