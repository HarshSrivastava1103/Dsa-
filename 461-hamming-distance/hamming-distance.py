class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        bit1 = ""
        bit2 = ""

        while x > 0 :
            bit1 += str(x%2)
            x = x//2 
        bit1 = bit1[::-1]

        while y > 0 :
            bit2 += str(y%2)
            y = y//2 
        bit2 = bit2[::-1]
        max_len = max(len(bit1), len(bit2))
        bit1 = bit1.zfill(max_len)
        bit2 = bit2.zfill(max_len)
        count = 0
        for i in range(max_len):
             if bit1[i] != bit2[i]:
                count += 1
        return count
 