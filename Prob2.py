class Solution:
    def minDominoRotations(self, tops: list[int], bottoms: list[int]) -> int:

        #Method 1 - Greedy 1 - Get occurrence count and try to get that number in all of top or all of bottom
        #TC O(n), SC O(1) -> map has at most 6 numbers (dice has max 6 numbers)
        # m={}
        # target=-1
        # for i in range(len(tops)):
        #     tnum=tops[i]
        #     m[tnum]=m.get(tnum,0)+1
        #     if m[tnum]==len(tops): #if any number occurs at least len(tops) (= len(bottoms)) times, it's the target
        #     #if 2 numbers both occur at least len(tops) times, either one works as they're mirror images of each other
        #     #eg: 2 and 4 both appear 6 times (len = 6) and are mirror images:
        #     #2,4,2,4,2,2
        #     #4,2,4,2,4,4
        #         target=tnum
        #         break
        #     bnum=bottoms[i]
        #     m[bnum]=m.get(bnum,0)+1
        #     if m[bnum]==len(tops):
        #         target=bnum
        #         break
        # if target==-1: return -1 #if nothing found -> -1
        #
        # tcount=bcount=0
        # for i in range(len(tops)):
        #     if tops[i]!=target and bottoms[i]!=target: #if this domino doesn't have target -> not possible -> -1
        #         return -1
        #     elif tops[i]!=target: #top is missing it, rotate to bring it up
        #         tcount+=1
        #     elif bottoms[i]!=target: #bottom is missing it, rotate to bring it down
        #         bcount+=1
        # return min(tcount,bcount)


        #Method 2 - Greedy 2 - the target must be on the first domino, so only tops[0] or bottoms[0] can work
        #TC O(n), SC O(1) -> no map needed
        def check(target): #min rotations to make all of tops or all of bottoms = target, -1 if not possible
            tcount=bcount=0
            for i in range(len(tops)):
                if tops[i]!=target and bottoms[i]!=target: #this domino doesn't have target at all -> not possible
                    return -1
                elif tops[i]!=target: #top is missing it, rotate to bring it up
                    tcount+=1
                elif bottoms[i]!=target: #bottom is missing it, rotate to bring it down
                    bcount+=1
                #if both halves are already target, no rotation needed, so neither count goes up
            return min(tcount,bcount)

        res=check(tops[0])
        if res!=-1: #if tops[0] works, bottoms[0] can't do better: if both work they're mirror images, so same count
            return res
        return check(bottoms[0])#if tops[0] isnt the one, then try bottoms[0]
