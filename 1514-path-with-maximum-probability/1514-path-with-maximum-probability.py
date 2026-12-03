import heapq

class Solution:
    def maxProbability(self, n, edges, succProb, start_node, end_node):
        graph = [[] for _ in range(n)]

        for i in range(len(edges)):
            a, b = edges[i]
            p = succProb[i]

            graph[a].append((b, p))
            graph[b].append((a, p))

        prob = [0] * n
        prob[start_node] = 1

        heap = [(-1, start_node)]

        while heap:
            probability, node = heapq.heappop(heap)
            probability = -probability

            if node == end_node:
                return probability

            if probability < prob[node]:
                continue

            for neighbor, p in graph[node]:
                new_prob = probability * p

                if new_prob > prob[neighbor]:
                    prob[neighbor] = new_prob
                    heapq.heappush(heap, (-new_prob, neighbor))

        return 0