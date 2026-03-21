class Solution:
    def reverseBits(self, n: int) -> int:
        binary_n = [0]*32
        for i in range(31, -1, -1):
            if n >= 2**i:
                binary_n[i] = 1
                n -= 2**i

        binary_result = binary_n[::-1]

        result = 0
        for i in range(32):
            if binary_result[i] == 1:
                result += 2**i

        return result


