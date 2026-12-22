def firstDuplicate(nums: list[int]) -> int:
    count={}
    for i in nums:
        if i in count: