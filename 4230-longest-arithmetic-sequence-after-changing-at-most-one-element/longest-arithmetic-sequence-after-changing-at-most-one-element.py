import numpy as np

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        a = np.asarray(nums, dtype=np.int64)

        d = np.diff(a)
        m = n - 1
        idx = np.arange(m, dtype=np.int64)

        fwd_same = np.empty(m, dtype=bool)
        fwd_same[0] = False
        fwd_same[1:] = d[:-1] == d[1:]

        fwd_reset = np.maximum.accumulate(np.where(~fwd_same, idx, 0))
        L_d = idx - fwd_reset + 1

        # If the entire difference array is constant, the whole array is arithmetic
        max_run = int(L_d.max())
        if max_run == m:
            return n

        bwd_same = np.empty(m, dtype=bool)
        bwd_same[-1] = False
        bwd_same[:-1] = d[:-1] == d[1:]

        rev_idx = idx[::-1]
        bwd_reset = np.minimum.accumulate(np.where(~bwd_same[::-1], rev_idx, m - 1))[::-1]
        R_d = bwd_reset - idx + 1

        best = max_run + 2

        dipole_sum = d[:-1] + d[1:]
        even_mask = (dipole_sum & 1) == 0
        s = dipole_sum >> 1

        left_ext = np.zeros(m - 1, dtype=np.int64)
        left_match = even_mask[1:] & (d[:-2] == s[1:])
        left_ext[1:] = np.where(left_match, L_d[:-2], 0)

        right_ext = np.zeros(m - 1, dtype=np.int64)
        right_match = even_mask[:-1] & (d[2:] == s[:-1])
        right_ext[:-1] = np.where(right_match, R_d[2:], 0)

        bridged_elements = np.where(even_mask, 3 + left_ext + right_ext, 0)

        return int(max(best, int(bridged_elements.max())))       