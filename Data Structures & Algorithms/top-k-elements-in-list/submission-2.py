class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        min_freq = len(nums)
        max_freq = 0
        for num in nums:
            freq[num] += 1
            max_freq = max(max_freq, freq[num])
            min_freq = min(min_freq, freq[num])
        
        bucket_count = max_freq - min_freq + 1
        buckets = [set() for _ in range(bucket_count)]

        for num in nums:
            buckets[freq[num] - min_freq].add(num)
        
        res = []
        for i in range(bucket_count - 1, -1, - 1):
            bucket = buckets[i]
            if bucket:
                for num in bucket:
                    if k == 0:
                        break
                    res.append(num)
                    k -= 1
                if k == 0:
                    break
        return res