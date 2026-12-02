class Solution:
    def isValidBST(self, root):
        def validate(node, minimum, maximum):
            if node is None:
                return True

            if node.val >= maximum or node.val <= minimum:
                return False

            left = validate(node.left, minimum, node.val)

            if not left:
                return left

            return validate(node.right, node.val, maximum)

        return validate(root, float('-inf'), float('inf'))