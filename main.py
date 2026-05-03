
def is_palindrome(arr):
    return list(filter(lambda x: (x == "".join(reversed(x))), arr))



if __name__ == "__main__":
    arr = ["php", "w3r", "python", "aaa", "java"]
    print(is_palindrome(arr))