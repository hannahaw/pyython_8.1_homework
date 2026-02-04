def add_one(some_list):
    s = ''
    for i in some_list:
        s = s + str(i)
    
    number = int(s)
    number = number + 1
    
    new_s = str(number)
    res = []
    
    for i in new_s:
        res.append(int(i))
        
    return res

if __name__ == "__main__":
    assert add_one([1, 2, 3, 4]) == [1, 2, 3, 5], 'Test1'
    assert add_one([9, 9, 9]) == [1, 0, 0, 0], 'Test2'
    assert add_one([0]) == [1], 'Test3'
    assert add_one([9]) == [1, 0], 'Test4'
    print("ОК")
