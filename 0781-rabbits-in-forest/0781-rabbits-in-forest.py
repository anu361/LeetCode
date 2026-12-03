class Solution:
    def numRabbits(self, answers):
        count = {}

        for x in answers:
            count[x] = count.get(x, 0) + 1

        result = 0

        for x in count:
            group = x + 1
            groups = (count[x] + group - 1) // group

            result += groups * group

        return result