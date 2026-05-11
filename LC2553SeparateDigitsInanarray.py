
class Solution:

    def separateDigits(self, arr):
        result = []
        for n in arr:
            result.extend(int(digit )for digit in str(n))
        return result




if __name__ == "__main__":
    sol = Solution()
    arr = [13, 41, 39, 28]
    print(sol.separateDigits(arr))