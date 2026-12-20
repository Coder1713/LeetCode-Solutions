class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
        n=len(boxTypes)
        boxTypes.sort(key=lambda x:x[1],reverse=True)
        ans=0
        for i in range(n):
            if(boxTypes[i][0]<=truckSize):
                ans+=boxTypes[i][1]*boxTypes[i][0]
                truckSize-=boxTypes[i][0]
            else:
                ans+=truckSize*boxTypes[i][1]
                break
        return ans
