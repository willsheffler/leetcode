import numpy as np

def binary_search(nums, target, lo=0, hi=-1, upper=False):
    if hi < 0: hi = len(nums)
    if not len(nums): return 0
    if hi - lo == 1:
        if nums[lo] == target: return lo, True
        elif nums[lo] > target: return lo, False
        elif len(nums) > hi and nums[hi] == target: return hi, True
        else: return hi, False
    mid = (lo+hi) // 2
    if nums[mid] < target or upper and nums[mid] == target:
        return binary_search(nums, target, mid, hi, upper=upper)
    else:
        return binary_search(nums, target, lo, mid, upper=upper)

def binary_search_lower(nums, target):
    return binary_search(nums, target, upper=False)

def binary_search_upper(nums, target):
    return binary_search(nums, target, upper=True)

def main():
    test_binary_search_lohi()
    test_binary_search_arange()
    test_binary_search_random()
    print("binary_search test pass")

def test_binary_search_lohi():
    assert binary_search_lower([], 6) == 0
    lo, match = binary_search_lower([6, 6, 6, 6], 6)
    assert lo == 0 and match
    lo, match = binary_search_lower([1, 2, 6, 6, 6, 6], 6)
    assert lo == 2 and match
    hi, match = binary_search_upper([6, 6, 6, 6], 6)
    assert hi == 3 and match
    hi, match = binary_search_upper([6, 6, 6, 6, 7, 8], 6)
    assert hi == 3 and match
    lo, match = binary_search_lower([6, 6, 6, 6], 5)
    assert lo == 0
    lo, match = binary_search_lower([6, 6, 6, 6], 7)
    assert lo == 4

def test_binary_search_arange():
    # nums = np.random.randint(100, size=7)
    # nums.sort()
    # target = np.random.randint(100)
    nums = np.arange(10)
    target = 4
    lo, match = binary_search_lower(nums, target)
    assert all(target <= nums[lo:])
    assert all(target > nums[:lo])
    hi, match = binary_search_upper(nums, target)
    assert all(target <= nums[hi:])
    assert all(target > nums[:hi])
    return

def test_binary_search_random():
    for maxint in (1, 10, 100, 1000):
        for i in range(1000):
            nums = np.random.randint(maxint, size=100)
            nums.sort()
            target = np.random.randint(10)
            lo, lomatch = binary_search_lower(nums, target)
            hi, himatch = binary_search_upper(nums, target)
            assert lo <= len(nums)
            assert lo == len(nums) and not lomatch or lomatch == (nums[lo] == target)
            assert hi <= len(nums)
            assert hi == len(nums) and not himatch or himatch == (nums[lo] == target)
            hi += himatch
            assert all(nums[:lo] < target)
            assert all(nums[lo:hi] == target)
            assert all(nums[hi:] > target)

if __name__ == '__main__':
    main()
