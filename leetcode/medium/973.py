# # class Solution:
#     # def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
#         for each point
#             calculate distance to the origin
#         then I will have a distances array
#         distances array store tuple (distance, index), where index is the index of the point in points list
#         initialize max-heap
#         for each element in distances array
#             if max heap size is less than k, I push the element into it
#             else, I compare element distance with heap top
#             if current elemtn distance is less than heap top distance, we pop the top and insert current element
# # 
#         create a topk list to return elements
#         for each element in the heap
#             we find the original point based on its index
#             add the point to topk list
#         return topk list
#         time complexity - O(nlogn)
#         memory - O(n)
# # 
#         # distances = []
#         # for i,(x,y) in enumerate(points):
#             # score = x*x + y*y
#             # distances.append([-score, i])
#         # 
#         # heap = []
#         # for point in distances:
#             # if len(heap) < k:
#                 # heapq.heappush(heap, point)
#             # elif abs(point[0]) < abs(heap[0][0]):
#                 # heapq.heappop(heap)
#                 # heapq.heappush(heap, point)
#         # 
#         # k_closest = [points[i] for _,i in heap]
#         # 
#         # return k_closest
# # 
# # 

from random import randint

class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        def distance_sq(point: list[int]) -> int:
            x, y = point
            return x * x + y * y

        left, right = 0, len(points) - 1
        target = k - 1

        while left < right:
            pivot = distance_sq(points[randint(left, right)])
            lt, i, gt = left, left, right

            while i <= gt:
                score = distance_sq(points[i])

                if score < pivot:
                    points[lt], points[i] = points[i], points[lt]
                    lt += 1
                    i += 1
                elif score > pivot:
                    points[i], points[gt] = points[gt], points[i]
                    gt -= 1
                else:
                    i += 1

            if target < lt:
                right = lt - 1
            elif target > gt:
                left = gt + 1
            else:
                break

        return points[:k]