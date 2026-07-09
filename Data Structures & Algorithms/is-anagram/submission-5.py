class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        order_one = sorted(s)
        ordered_s = "".join(order_one)
        order_two = sorted(t)
        ordered_t = "".join(order_two)
        return ordered_s == ordered_t