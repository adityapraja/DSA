class Solution:
    def calPoints(self, operations: list[str]) -> int:
        record = []
        
        for op in operations:
            if op == '+':
                record.append(record[-1] + record[-2])
            elif op == 'D':
                record.append(record[-1] * 2)
            elif op == 'C':
                record.pop()
            else:
                record.append(int(op))
            
        sum = 0
        for i in range(len(record)):
            sum+=record[i]
        
        return sum
         