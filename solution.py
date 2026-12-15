
class Solution:
    def longestValidParentheses(self, s: str) -> int:
        # Store the indexes of opening parentheses
        stack = [-1]

        max_length = 0

        for i in range(len(s)):

            if s[i] == '(':
                # Store the index of the opening bracket
                stack.append(i)

            else:
                # Remove the last opening bracket or boundary
                stack.pop()

                if not stack:
                    # Update the boundary when no matching
                    # opening bracket is available
                    stack.append(i)

                else:
                    # Calculate the length of the valid substring
                    current_length = i - stack[-1]

                    # Keep track of the longest valid substring
                    max_length = max(max_length, current_length)

        return max_length


# Example test cases
if __name__ == "__main__":
    solution = Solution()

    print(solution.longestValidParentheses("(()"))      # Output: 2
    print(solution.longestValidParentheses(")()())"))   # Output: 4
    print(solution.longestValidParentheses(""))         # Output: 0
