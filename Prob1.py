class Solution:
    def shortestWay(self, source: str, target: str) -> int:
        #Method 1 - Exhaustive - starting at index i of target, try every possible next piece target[i:i+L]. If that piece is a
        #subsequence of source, use it and recurse on the rest. Keep the minimum.
        #TC O(2^n * m) => n = len(target), m = len(source): 2^n ways to cut target, each piece checked against source in O(m)
        #SC O(n) - recursion depth up to n (one call per cut)

        # def isSubseq(piece): #two pointers: can piece be picked in order out of source?
        #     j=0
        #     for ch in source:
        #         if j<len(piece) and piece[j]==ch:
        #             j+=1
        #     return True if j==len(piece) else False

        # def helper(i): #min pieces to form target[i:]
        #     #base
        #     if i==len(target):
        #         return 0
        #     #logic
        #     best=float('inf')
        #     for end in range(i+1,len(target)+1): #try every piece target[i:end]
        #         if isSubseq(target[i:end]):
        #             best=min(best,1+helper(end))
        #     return best

        # res=helper(0)
        # return res if res!=float('inf') else -1

        #Method 2 - Greedy, 2 pointers - match as much of target as possible in each pass over source
        #TC O(n * m) => len(target), m = len(source): each char of target can take up to a full pass of source
        #SC O(1) - set holds at most 26 chars

        # s=set(source) #all chars of source, to catch impossible chars right away
        # i=0 #pointer on source
        # j=0 #pointer on target
        # count=1 #we're on the first pass

        # while j<len(target):
        #     if target[j] not in s: #char doesn't exist in source -> can never be formed
        #         return -1
        #     if source[i]==target[j]: #match: move both
        #         i+=1
        #         j+=1
        #     else: #no match: move only on source
        #         i+=1
        #     if i==len(source) and j<len(target): #source used up but target isn't done -> start a new pass
        #         count+=1
        #         i=0

        # return count

        #Method 3 - Greedy + map of indices + binary search - instead of stepping i one by one through source,
        #jump straight to the next occurrence of target[j] at or after i using a ceiling binary search
        #TC O(m + n log k) => m = len(source) to build the map, n = len(target) binary searches each O(log k), k=avg len of lists in map
        #SC O(m) - map stores every index of source

        m={} #char -> sorted list of its indices in source (appended in increasing order, so already sorted)

        for i in range(len(source)):
            m.setdefault(source[i],[]).append(i) #do this or do below. DONT DO m.get(source[i],[])+[i]
            #cause each time + copies the existing list to a new list and adds i -> O(k^2) for a char appearing k times, O(m^2) worst case
            # m[source[i]]=m.get(source[i],[])
            # m[source[i]].append(i)


        def ceiling_binsearch(arr,x): #smallest VALUE (index in source) in arr that is >= x, -1 if none
            low=0
            high=len(arr)-1
            ans=-1

            while low<=high:
                mid=low+(high-low)//2
                if arr[mid]>=x:
                    ans=arr[mid] #it works, so save it (the value, since we need the position in source)
                    high=mid-1 #look LEFT for a smaller one
                else:
                    low=mid+1
            return ans

        i=0 #next position in source we're allowed to use in the current pass
        count=1 #we're already on the first pass
        for j in range(len(target)):
            ch=target[j]
            if ch not in m: #char doesn't exist in source -> target can never be formed
                return -1
            index=ceiling_binsearch(m[ch],i) #next occurrence of ch at or after i in this pass
            if index==-1: #no ch left in this pass -> start a new pass and take ch's first occurrence
                count+=1
                index=m[ch][0] #if there are none left on the right side, then that means net occurence is on the left side -> 0th index in m[ch] list
            i=index+1 #the next char of target must come after this one in source
        return count
        
