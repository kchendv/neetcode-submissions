class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # prefix * postfix
        N = len(nums)
        pre = [1]
        post = [1]
        for i in range(N):
            pre.append(pre[-1] * nums[i])
            post.append(post[-1] * nums[N - i - 1])
        
        return [pre[i] * post[N - 1 - i] for i in range(N)]    
