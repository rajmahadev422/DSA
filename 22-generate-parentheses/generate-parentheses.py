class Solution:
    def f(self, a: int, b: int, st: list[str] = []):
        if a <= 0 and b <= 0:
            self.ans.append("".join(st))
            return
        if a <= 0:
            st.append(")")
            self.f(a, b-1, st)
            st.pop()
        else:
            if a >= b:
                st.append("(")
                self.f(a=a-1, b=b, st=st)
                st.pop()
            else:
                st.append("(")
                self.f(a=a-1, b=b, st=st)
                st.pop()
                st.append(")")
                self.f(a=a, b=b-1, st=st)
                st.pop()
    
    def generateParenthesis(self, n: int) -> list[str]:
        self.ans = []
        self.f(n, n)
        return self.ans