class Solution:
    def countSeniors(self, details: List[str]) -> int:
        total = 0
        age = 0
        for item in details:
            age=item[11:13]
            if int(age)>60:
                total+=1
        return total