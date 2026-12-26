class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ans = set()
        for bulb in bulbs:
            if bulb in ans:
                ans.remove(bulb)
            else:
                ans.add(bulb)
        
        ans_list = list(ans)
        ans_list.sort()
        return ans_list