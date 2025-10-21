import numpy as np
from binary_search import binary_search

def main():
    test_median()

def test_median():
    nums1 = np.random.randint(100, size=7)
    nums2 = np.random.randint(100, size=13)
    nums1.sort()
    nums2.sort()
    print(nums1)
    print(nums2)

if __name__ == '__main__':
    main()
