# leetcode

My LeetCode solve log. A local script pulls my accepted submissions into
problem directories. The index and `problems.json` are generated from those
directories, and every solution runs its example cases in CI.

<!-- INDEX:BEGIN -->
**Solved:** 94 total | 14 easy | 75 medium | 5 hard

| # | Title | Difficulty | Topics | Language | Solved |
| ---: | --- | --- | --- | --- | --- |
| 1 | [Two Sum](0001-two-sum/0001-two-sum.py) | Easy | Array, Hash Table | Python | 2026-08-27 |
| 2 | [Add Two Numbers](0002-add-two-numbers/0002-add-two-numbers.py) | Medium | Linked List, Math, Recursion | Python | 2026-11-02 |
| 3 | [Longest Substring Without Repeating Characters](0003-longest-substring-without-repeating-characters/0003-longest-substring-without-repeating-characters.py) | Medium | Hash Table, String, Sliding Window | Python | 2026-08-17 |
| 4 | [Median of Two Sorted Arrays](0004-median-of-two-sorted-arrays/0004-median-of-two-sorted-arrays.py) | Hard | Array, Binary Search, Divide and Conquer | Python | 2026-11-11 |
| 5 | [Longest Palindromic Substring](0005-longest-palindromic-substring/0005-longest-palindromic-substring.py) | Medium | Two Pointers, String, Dynamic Programming, Manacher | Python | 2026-12-01 |
| 11 | [Container With Most Water](0011-container-with-most-water/0011-container-with-most-water.py) | Medium | Array, Two Pointers, Greedy | Python | 2026-09-15 |
| 15 | [3Sum](0015-3sum/0015-3sum.py) | Medium | Array, Two Pointers, Sorting | Python | 2026-08-16 |
| 17 | [Letter Combinations of a Phone Number](0017-letter-combinations-of-a-phone-number/0017-letter-combinations-of-a-phone-number.py) | Medium | Hash Table, String, Backtracking | Python | 2026-11-16 |
| 19 | [Remove Nth Node From End of List](0019-remove-nth-node-from-end-of-list/0019-remove-nth-node-from-end-of-list.py) | Medium | Linked List, Two Pointers | Python | 2026-11-01 |
| 20 | [Valid Parentheses](0020-valid-parentheses/0020-valid-parentheses.py) | Easy | String, Stack, Bracket Sequences | Python | 2026-08-18 |
| 21 | [Merge Two Sorted Lists](0021-merge-two-sorted-lists/0021-merge-two-sorted-lists.py) | Easy | Linked List, Recursion | Python | 2026-10-29 |
| 23 | [Merge k Sorted Lists](0023-merge-k-sorted-lists/0023-merge-k-sorted-lists.py) | Hard | Linked List, Divide and Conquer, Heap (Priority Queue), Merge Sort | Python | 2026-11-08 |
| 33 | [Search in Rotated Sorted Array](0033-search-in-rotated-sorted-array/0033-search-in-rotated-sorted-array.py) | Medium | Array, Binary Search | Python | 2026-10-30 |
| 39 | [Combination Sum](0039-combination-sum/0039-combination-sum.py) | Medium | Array, Backtracking | Python | 2026-11-12 |
| 40 | [Combination Sum II](0040-combination-sum-ii/0040-combination-sum-ii.py) | Medium | Array, Backtracking | Python | 2026-11-15 |
| 46 | [Permutations](0046-permutations/0046-permutations.py) | Medium | Array, Backtracking | Python | 2026-11-11 |
| 48 | [Rotate Image](0048-rotate-image/0048-rotate-image.py) | Medium | Array, Math, Matrix | Python | 2026-08-30 |
| 49 | [Group Anagrams](0049-group-anagrams/0049-group-anagrams.py) | Medium | Array, Hash Table, String, Sorting | Python | 2026-08-27 |
| 51 | [N-Queens](0051-n-queens/0051-n-queens.py) | Hard | Array, Backtracking, Algorithm X | Python | 2026-11-18 |
| 54 | [Spiral Matrix](0054-spiral-matrix/0054-spiral-matrix.py) | Medium | Array, Matrix, Simulation | Python | 2026-09-15 |
| 62 | [Unique Paths](0062-unique-paths/0062-unique-paths.py) | Medium | Math, Dynamic Programming, Combinatorics | Python | 2026-12-22 |
| 64 | [Minimum Path Sum](0064-minimum-path-sum/0064-minimum-path-sum.py) | Medium | Array, Dynamic Programming, Matrix | Python | 2026-12-23 |
| 72 | [Edit Distance](0072-edit-distance/0072-edit-distance.py) | Medium | String, Dynamic Programming | Python | 2026-12-28 |
| 73 | [Set Matrix Zeroes](0073-set-matrix-zeroes/0073-set-matrix-zeroes.py) | Medium | Array, Hash Table, Matrix | Python | 2026-09-01 |
| 74 | [Search a 2D Matrix](0074-search-a-2d-matrix/0074-search-a-2d-matrix.py) | Medium | Array, Binary Search, Matrix | Python | 2026-08-25 |
| 78 | [Subsets](0078-subsets/0078-subsets.py) | Medium | Array, Backtracking, Bit Manipulation | Python | 2026-11-11 |
| 79 | [Word Search](0079-word-search/0079-word-search.py) | Medium | Array, String, Backtracking, Depth-First Search, Matrix | Python | 2026-11-13 |
| 84 | [Largest Rectangle in Histogram](0084-largest-rectangle-in-histogram/0084-largest-rectangle-in-histogram.py) | Hard | Array, Stack, Monotonic Stack, Range Minimum/Maximum Query | Python | 2026-08-20 |
| 90 | [Subsets II](0090-subsets-ii/0090-subsets-ii.py) | Medium | Array, Backtracking, Bit Manipulation | Python | 2026-11-14 |
| 91 | [Decode Ways](0091-decode-ways/0091-decode-ways.py) | Medium | String, Dynamic Programming | Python | 2026-12-03 |
| 98 | [Validate Binary Search Tree](0098-validate-binary-search-tree/0098-validate-binary-search-tree.py) | Medium | Tree, Depth-First Search, Binary Search Tree, Binary Tree | Python | 2026-11-07 |
| 102 | [Binary Tree Level Order Traversal](0102-binary-tree-level-order-traversal/0102-binary-tree-level-order-traversal.py) | Medium | Tree, Breadth-First Search, Binary Tree | Python | 2026-11-06 |
| 105 | [Construct Binary Tree from Preorder and Inorder Traversal](0105-construct-binary-tree-from-preorder-and-inorder-traversal/0105-construct-binary-tree-from-preorder-and-inorder-traversal.py) | Medium | Array, Hash Table, Divide and Conquer, Tree, Binary Tree | Python | 2026-11-08 |
| 121 | [Best Time to Buy and Sell Stock](0121-best-time-to-buy-and-sell-stock/0121-best-time-to-buy-and-sell-stock.py) | Easy | Array, Dynamic Programming | Python | 2026-08-17 |
| 125 | [Valid Palindrome](0125-valid-palindrome/0125-valid-palindrome.py) | Easy | Two Pointers, String | Python | 2026-08-26 |
| 127 | [Word Ladder](0127-word-ladder/0127-word-ladder.py) | Hard | Hash Table, String, Breadth-First Search, Bidirectional Search | Python | 2026-11-28 |
| 128 | [Longest Consecutive Sequence](0128-longest-consecutive-sequence/0128-longest-consecutive-sequence.py) | Medium | Array, Hash Table, Union-Find | Python | 2026-08-14 |
| 130 | [Surrounded Regions](0130-surrounded-regions/0130-surrounded-regions.py) | Medium | Array, Depth-First Search, Breadth-First Search, Union-Find, Matrix | Python | 2026-11-23 |
| 131 | [Palindrome Partitioning](0131-palindrome-partitioning/0131-palindrome-partitioning.py) | Medium | String, Dynamic Programming, Backtracking | Python | 2026-11-17 |
| 133 | [Clone Graph](0133-clone-graph/0133-clone-graph.py) | Medium | Hash Table, Depth-First Search, Breadth-First Search, Graph Theory | Python | 2026-11-22 |
| 138 | [Copy List with Random Pointer](0138-copy-list-with-random-pointer/0138-copy-list-with-random-pointer.py) | Medium | Hash Table, Linked List | Python | 2026-11-02 |
| 139 | [Word Break](0139-word-break/0139-word-break.py) | Medium | Array, Hash Table, String, Dynamic Programming, Trie, Memoization, Brute-Force Search | Python | 2026-12-06 |
| 141 | [Linked List Cycle](0141-linked-list-cycle/0141-linked-list-cycle.py) | Easy | Hash Table, Linked List, Two Pointers | Python | 2026-10-31 |
| 143 | [Reorder List](0143-reorder-list/0143-reorder-list.py) | Medium | Linked List, Two Pointers, Stack, Recursion | Python | 2026-10-31 |
| 146 | [LRU Cache](0146-lru-cache/0146-lru-cache.py) | Medium | Hash Table, Linked List, Design, Doubly-Linked List | Python | 2026-11-05 |
| 152 | [Maximum Product Subarray](0152-maximum-product-subarray/0152-maximum-product-subarray.py) | Medium | Array, Dynamic Programming | Python | 2026-12-05 |
| 153 | [Find Minimum in Rotated Sorted Array](0153-find-minimum-in-rotated-sorted-array/0153-find-minimum-in-rotated-sorted-array.py) | Medium | Array, Binary Search | Python | 2026-10-29 |
| 155 | [Min Stack](0155-min-stack/0155-min-stack.py) | Medium | Stack, Design | Python | 2026-08-18 |
| 167 | [Two Sum II - Input Array Is Sorted](0167-two-sum-ii-input-array-is-sorted/0167-two-sum-ii-input-array-is-sorted.py) | Medium | Array, Two Pointers, Binary Search | Python | 2026-08-16 |
| 198 | [House Robber](0198-house-robber/0198-house-robber.py) | Medium | Array, Dynamic Programming | Python | 2026-11-29 |
| 199 | [Binary Tree Right Side View](0199-binary-tree-right-side-view/0199-binary-tree-right-side-view.py) | Medium | Tree, Depth-First Search, Breadth-First Search, Binary Tree | Python | 2026-11-07 |
| 200 | [Number of Islands](0200-number-of-islands/0200-number-of-islands.py) | Medium | Array, Depth-First Search, Breadth-First Search, Union-Find, Matrix | Python | 2026-08-31 |
| 206 | [Reverse Linked List](0206-reverse-linked-list/0206-reverse-linked-list.py) | Easy | Linked List, Recursion | Python | 2026-10-29 |
| 207 | [Course Schedule](0207-course-schedule/0207-course-schedule.py) | Medium | Depth-First Search, Breadth-First Search, Graph Theory, Topological Sort, Directed Acyclic Graph | Python | 2026-11-25 |
| 208 | [Implement Trie (Prefix Tree)](0208-implement-trie-prefix-tree/0208-implement-trie-prefix-tree.py) | Medium | Hash Table, String, Design, Trie | Python | 2026-11-09 |
| 210 | [Course Schedule II](0210-course-schedule-ii/0210-course-schedule-ii.py) | Medium | Depth-First Search, Breadth-First Search, Graph Theory, Topological Sort | Python | 2026-11-26 |
| 211 | [Design Add and Search Words Data Structure](0211-design-add-and-search-words-data-structure/0211-design-add-and-search-words-data-structure.py) | Medium | String, Depth-First Search, Design, Trie | Python | 2026-11-09 |
| 213 | [House Robber II](0213-house-robber-ii/0213-house-robber-ii.py) | Medium | Array, Dynamic Programming | Python | 2026-11-30 |
| 215 | [Kth Largest Element in an Array](0215-kth-largest-element-in-an-array/0215-kth-largest-element-in-an-array.py) | Medium | Array, Divide and Conquer, Sorting, Heap (Priority Queue), Quickselect | Python | 2026-11-10 |
| 226 | [Invert Binary Tree](0226-invert-binary-tree/0226-invert-binary-tree.py) | Easy | Tree, Depth-First Search, Breadth-First Search, Binary Tree | Python | 2026-11-03 |
| 230 | [Kth Smallest Element in a BST](0230-kth-smallest-element-in-a-bst/0230-kth-smallest-element-in-a-bst.py) | Medium | Tree, Depth-First Search, Binary Search Tree, Binary Tree | Python | 2026-11-08 |
| 235 | [Lowest Common Ancestor of a Binary Search Tree](0235-lowest-common-ancestor-of-a-binary-search-tree/0235-lowest-common-ancestor-of-a-binary-search-tree.py) | Medium | Tree, Depth-First Search, Binary Search Tree, Binary Tree | Python | 2026-11-06 |
| 238 | [Product of Array Except Self](0238-product-of-array-except-self/0238-product-of-array-except-self.py) | Medium | Array, Prefix Sum | Python | 2026-08-13 |
| 287 | [Find the Duplicate Number](0287-find-the-duplicate-number/0287-find-the-duplicate-number.py) | Medium | Array, Two Pointers, Binary Search, Bit Manipulation | Python | 2026-11-04 |
| 300 | [Longest Increasing Subsequence](0300-longest-increasing-subsequence/0300-longest-increasing-subsequence.py) | Medium | Array, Binary Search, Dynamic Programming, Longest Increasing Subsequence | Python | 2026-12-07 |
| 309 | [Best Time to Buy and Sell Stock with Cooldown](0309-best-time-to-buy-and-sell-stock-with-cooldown/0309-best-time-to-buy-and-sell-stock-with-cooldown.py) | Medium | Array, Dynamic Programming | Python | 2026-12-25 |
| 322 | [Coin Change](0322-coin-change/0322-coin-change.py) | Medium | Array, Dynamic Programming, Breadth-First Search, Knapsack Problem, Complete Knapsack | Python | 2026-12-04 |
| 347 | [Top K Frequent Elements](0347-top-k-frequent-elements/0347-top-k-frequent-elements.py) | Medium | Array, Hash Table, Divide and Conquer, Sorting, Heap (Priority Queue), Bucket Sort, Counting, Quickselect | Python | 2026-08-13 |
| 416 | [Partition Equal Subset Sum](0416-partition-equal-subset-sum/0416-partition-equal-subset-sum.py) | Medium | Array, Dynamic Programming, Knapsack Problem, 0-1 Knapsack | Python | 2026-12-08 |
| 417 | [Pacific Atlantic Water Flow](0417-pacific-atlantic-water-flow/0417-pacific-atlantic-water-flow.py) | Medium | Array, Depth-First Search, Breadth-First Search, Matrix | Python | 2026-11-24 |
| 424 | [Longest Repeating Character Replacement](0424-longest-repeating-character-replacement/0424-longest-repeating-character-replacement.py) | Medium | Hash Table, String, Sliding Window | Python | 2026-08-25 |
| 494 | [Target Sum](0494-target-sum/0494-target-sum.py) | Medium | Array, Dynamic Programming, Backtracking, Knapsack Problem, 0-1 Knapsack | Python | 2026-12-27 |
| 496 | [Next Greater Element I](0496-next-greater-element-i/0496-next-greater-element-i.py) | Easy | Array, Hash Table, Stack, Monotonic Stack | Python | 2026-09-01 |
| 518 | [Coin Change II](0518-coin-change-ii/0518-coin-change-ii.py) | Medium | Array, Dynamic Programming, Knapsack Problem, Complete Knapsack | Python | 2026-12-26 |
| 543 | [Diameter of Binary Tree](0543-diameter-of-binary-tree/0543-diameter-of-binary-tree.py) | Easy | Tree, Depth-First Search, Binary Tree | Python | 2026-11-05 |
| 560 | [Subarray Sum Equals K](0560-subarray-sum-equals-k/0560-subarray-sum-equals-k.py) | Medium | Array, Hash Table, Prefix Sum | Python | 2026-08-27 |
| 566 | [Reshape the Matrix](0566-reshape-the-matrix/0566-reshape-the-matrix.py) | Easy | Array, Matrix, Simulation | Python | 2026-08-30 |
| 572 | [Subtree of Another Tree](0572-subtree-of-another-tree/0572-subtree-of-another-tree.py) | Easy | Tree, Depth-First Search, String Matching, Binary Tree, Hash Function | Python | 2026-11-06 |
| 621 | [Task Scheduler](0621-task-scheduler/0621-task-scheduler.py) | Medium | Array, Hash Table, Greedy, Sorting, Heap (Priority Queue), Counting | Python | 2026-11-10 |
| 643 | [Maximum Average Subarray I](0643-maximum-average-subarray-i/0643-maximum-average-subarray-i.py) | Easy | Array, Sliding Window | Python | 2026-08-27 |
| 647 | [Palindromic Substrings](0647-palindromic-substrings/0647-palindromic-substrings.py) | Medium | Two Pointers, String, Dynamic Programming | Python | 2026-12-02 |
| 684 | [Redundant Connection](0684-redundant-connection/0684-redundant-connection.py) | Medium | Depth-First Search, Breadth-First Search, Union-Find, Graph Theory | Python | 2026-11-27 |
| 695 | [Max Area of Island](0695-max-area-of-island/0695-max-area-of-island.py) | Medium | Array, Depth-First Search, Breadth-First Search, Union-Find, Matrix | Python | 2026-11-19 |
| 704 | [Binary Search](0704-binary-search/0704-binary-search.py) | Easy | Array, Binary Search | Python | 2026-10-29 |
| 739 | [Daily Temperatures](0739-daily-temperatures/0739-daily-temperatures.py) | Medium | Array, Stack, Monotonic Stack | Python | 2026-08-19 |
| 853 | [Car Fleet](0853-car-fleet/0853-car-fleet.py) | Medium | Array, Stack, Sorting, Monotonic Stack | Python | 2026-08-19 |
| 875 | [Koko Eating Bananas](0875-koko-eating-bananas/0875-koko-eating-bananas.py) | Medium | Array, Binary Search | Python | 2026-10-29 |
| 973 | [K Closest Points to Origin](0973-k-closest-points-to-origin/0973-k-closest-points-to-origin.py) | Medium | Array, Math, Divide and Conquer, Geometry, Sorting, Heap (Priority Queue), Quickselect | Python | 2026-11-10 |
| 981 | [Time Based Key-Value Store](0981-time-based-key-value-store/0981-time-based-key-value-store.py) | Medium | Hash Table, String, Binary Search, Design | Python | 2026-11-02 |
| 994 | [Rotting Oranges](0994-rotting-oranges/0994-rotting-oranges.py) | Medium | Array, Breadth-First Search, Matrix | Python | 2026-09-03 |
| 1143 | [Longest Common Subsequence](1143-longest-common-subsequence/1143-longest-common-subsequence.py) | Medium | String, Dynamic Programming, Longest Common Subsequence | Python | 2026-12-24 |
| 1448 | [Count Good Nodes in Binary Tree](1448-count-good-nodes-in-binary-tree/1448-count-good-nodes-in-binary-tree.py) | Medium | Tree, Depth-First Search, Breadth-First Search, Binary Tree | Python | 2026-11-07 |
| 2043 | [Simple Bank System](2043-simple-bank-system/2043-simple-bank-system.py) | Medium | Array, Hash Table, Design, Simulation | Python | 2026-09-20 |
| 3043 | [Find the Length of the Longest Common Prefix](3043-find-the-length-of-the-longest-common-prefix/3043-find-the-length-of-the-longest-common-prefix.py) | Medium | Array, Hash Table, String, Trie | Python | 2026-09-20 |
<!-- INDEX:END -->

## Adding solutions

Directories may use a numbered name such as `0347-top-k-frequent-elements` or
a plain problem slug. Add `tests.py` with a `run(solution)` function for Python;
the runner imports the solution file and passes its module to that function.
For C++, add `tests_cpp.cpp` with a `main()` containing the cases. The runner
combines it with the solution, compiles with `g++ -std=c++20`, and runs it.
Optional `meta.yaml` can supply missing metadata, for example
`difficulty: Medium` and `topics: [Array, Hash Table]`. Run
`python3 tools/run_tests.py` and `python3 tools/generate_index.py` before a push.
