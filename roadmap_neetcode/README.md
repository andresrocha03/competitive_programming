# Roadmap

This is dedicated for solving the problems of the neetcode roadmap available in this [link](https://neetcode.io/problems/duplicate-integer?list=neetcode150)

# Problems

### Hashing

Notes:

CPP:

    - map and unordered_map are containers that store data in the form of key-value pairs. Maps are implemented using red-black trees and unordered_maps are implemented using hash_tables.
    - set store ordered data, implemented with self balancing BST. unordered_set implemented using hash_table.

Python:

    - use defauldict to automatically create a default value when a key is accessed for the first time.
    - python's dictionary is a hash table.

- [Contains duplicate](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/hashing/duplicate.cpp)
- [Anagram](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/hashing/anagram.cpp)
- [TwoSum](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/hashing/twosum.cpp)
- [Group Anagram](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/hashing/group_anagram.cpp)
- [TopK](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/hashing/topkfrequent.cpp)
- [Encode](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/hashing/encode.cpp)
- [Product](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/hashing/product.cpp)
- [Sudoku](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/hashing/sudoku.cpp)
- [Longest Sequence](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/hashing/longseq.cpp)

### Stack

CPP:

    - stack container is a proper data structure for these problems
    - define a bool function sortCondition to combine with sort() and give your own sense to sorting

Python:

    - it is possible to use a list or import a deque from collection's module.

- [Valid Parentheses](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/stack/parentheses.cpp)
- [MinStack](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/stack/minstack.cpp)
- [Reverse Polish](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/stack/polish.cpp)
- [Daily Temperatures](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/stack/temperature.cpp)
- [Car fleet](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/stack/carfleet)
- [Rect](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/stack/rectangle.cpp)

### Two pointers

Notes:

    - Use isalnum() to check whether a char is alphanumeric or not;

- [Palindrome](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/two_pointers/palindrome)
- [TwoSum](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/two_pointers/twosum.cpp)
- [3sum](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/two_pointers/3sum.cpp)
- [Container with most water](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/two_pointers/container.cpp)
- [Trapping Rain Water](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/two_pointers/trapping_water.cpp)

### Binary Search

Notes:

    - There is two ways of coding binary search: use an interval and work with two pointers, keeping the right answer inside that interval; or use a binary jump size to iterate the array, jumping when it is convenient until you reach the correct answer.

    - We can use binary search in functions to find the minimum solution for a problem.

    - Sometimes we use l < r, when we are sure that l==r returns the correct candidate. Others, we use l<=r, when we want to evaluate all possible candidates until none is left.

    - Consider the stack of recursion when computing the complexity of space.

- [Binary Search](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/binary_search/bin_search.cpp)

- [Search a 2D Matrix](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/binary_search/2dmatrix.cpp)

- [Koko Eating Bananas](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/binary_search/kokobananas.cpp)

- [Minimum in Rotated Array](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/binary_search/rot_min_array.cpp)

- [Search in Rotated Array](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/binary_search/bin_search.cpp)

- [Time based key-value store](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/binary_search/time_store.cpp)

- [Find Median of Sorted Arrays](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/binary_search/find_median.cpp)

### Sliding Window

Notes: - Usually we can assume O(1) for unordered containers operations, but in the worst case there can be collisions. Then, we would have to traverse a bucket to do operations and complexity would be O(N) - this is very specific and unusual for competitive programming problems not focused in adversarial hashing.

- [Best time to Buy and Sell Stock](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/slinding_window/stock.cpp)

- [Longest Substring Without Repeating Characters](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/slinding_window/subtring.cpp)

- [Longest Repeating Character Replacement](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/slinding_window/replace.cpp)

- [Permutation in String](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/slinding_window/permutation.cpp)

- [Minimum Window Substring](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/slinding_window/min_substring.cpp)

- [Sliding Window Maximum](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/sliding_window/slidingmax.cpp)

### Linked List

Notes: - When we have a pointer, we use * to dereference it. If the pointer points to some object, we can use -> to simultaneously dereference and have access to the attributes. Ex: (*node).val = node->val, where node is a pointer to an object with attribute val.

    - Accessing front or back in vector is constant. Removing back as well. Removing in front is linear in the vector size.

    - Shallow copy copies the address, while deep copy creates a new object.

    - Floyd's cycle detection algorithm uses two pointers (one fast and slow). If they match, we have found a cycle.

    - List is implemented as a double linked list in cpp.

- [Reverse Linked List](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/linked_list/reverse.cpp)

- [Merge Two Sorted Linked Lists](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/linked_list/merge.cpp)

- [Linked List Cycle Detection](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/linked_list/cycle.cpp)

- [Reorder Linked List](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/linked_list/reorder.cpp)

- [Remove Nth Node from the end of the list](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/linked_list/remove.cpp)

- [Copy Linked List With Random Pointer](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/linked_list/copy.cpp)

- [Add Two Numbers](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/linked_list/add.cpp)

- [Find the Duplicate Number](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/linked_list/duplicate.cpp)

- [LRU Cache](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/linked_list/lru_cache.cpp)

### Trees

Notes: - Depth and height are both node properties. - Depth is the distance to the root. - Height is the longest distance to a leaf.

    - BST: A Binary Search Tree (BST) is a tree in which the values of all nodes in the left subtree of a node are less than the node's value, and the values of all nodes in the right subtree are greater than the node's value.

    - top() method only works for stack and prioirty queue, the other containers use front() and back().

    - When  we do vec.push_back(vec2), CPP copies the content of vec2 (another vector), it is not a deep copy.

- [Invert Binary Tree](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/trees/invert.cpp)

- [Maximum Depth of Binary Tree](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/trees/maxdepth.cpp)

- [Diameter of Binary Tree](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/trees/diameter.cpp)

- [Balanced Binary Tree](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/trees/balanced.cpp)

- [Same Binary Tree](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/trees/same.cpp)

- [Subtree of Another Tree](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/trees/subtree.cpp)

- [Lowest Common Ancestor in inary Search Tree](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/trees/ancestor.cpp)

- [Binary Tree Level Order Traversal](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/trees/traversal.cpp)

- [Binary Tree Right Side View](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/trees/rightsideview.cpp)

- [Count Good Nodes in Binary Tree](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/trees/goodnodes.cpp)

- [Valid Binary Search Tree](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/trees/valid.cpp)

- [Kth Smallest Element in a Binary Search Tree](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/trees/k-smallest.cpp)

- [Construct Binary Tree from preorder and inorder traversal](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/trees/pre-and-in-order.cpp)

### Tries

- [Implement Trie prefix tree](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/trie/trie.cpp)

- [Design word and add data structure](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/trie/word-search.cpp)

### Backtracking

- [Subsets](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/backtracking/substes.cpp)

- [Combination Sum](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/backtracking/combination.cpp)

- [Combination Sum II](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/backtracking/combinations2.cpp)

- [Permutations](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/backtracking/permutations.cpp)

- [Subsets II](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/backtracking/subsets2.cpp)

- [Generate Parentheses](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/backtracking/parentheses.cpp)

- [Word Search](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/backtracking/board.cpp)

- [Palindrome Partitioning](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/backtracking/palindrome.cpp)

- [Letter Combinations of a Phone Number](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/backtracking/digits.cpp)

### Heap

Notes: - We can use lambda function to declare a personalized comparator auto compare = [](const T& a, const T& b) {return condition;}; The condition should be true when we want a to come before (to be "less" than) b.

- [Kth Largest Element in a Stream](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/heap/klargeest2.cpp)

- [Last Stone Weight](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/heap/stones.cpp)

- [K closest points to the origing](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/heap/points.cpp)

- [Kth largest element in an array](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/heap/klargeest2.cpp)

- [Task Scheduler](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/heap/klargeest2.cpp)

- [Design Twitter](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/heap/twitter.cpp)

### Dynamic Programming 1D

- [Climbing Stairs](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/dp/stairs.py)

- [Min Cost Clibing Stairs](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/dp/mincoststair.py)

- [House Robber](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/dp/houserob.py)

- [House Rober II](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/dp/houserob2.py)

- [Longest Palindromic Substring](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/dp/palind.py)

- [Palindromic Substrings](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/dp/palind2.py)

- [Decode Ways](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/dp/decode.py)

- [Coin Change](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/dp/coins.py)

- [Word Break](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/dp1d/wordbreak.py)

- [Longest Increasing Subsequence](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/dp1d/longest.py)

- [Partition Equal Subset Sum](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/dp1d/subsetsum.py)

### Dynamic Programming 2D

- [Unique Paths](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/dp2d/unique_paths.py)

- [Interleaving Strings](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/dp2d/interleaving.py)

- [Edit Distance](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/dp2d/edit_distance.py)


### Graphs

- [Number of Islands](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/graphs/numislands.py)

- [Max Area of Island](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/graphs/maxareaislands.py)

- [Clone Graph](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/graphs/clone_graph.py)

- [Islands and Treasures](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/graphs/islandsntreasures.py)

### Advanced Graphs

- [Network Delay Time](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/advanced_graphs/network.py)


### Intervals

- [Meeting Rooms II](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/intervals/meeting2.py)


### Greedy

- [Maximum Subarray](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/greedy/maxsubarray.py)

- [Hand of Straights](https://github.com/andresrocha03/competitive_programming/blob/main/roadmap_neetcode/greedy/straights.py)