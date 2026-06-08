def sum(number_1: int, number_2: int) -> int:
    """_summary_

    Args:
        number_1 (int): _description_
        number_2 (int): _description_

    Raises:
        TypeError: _description_

    Returns:
        int: _description_
    """
    
    if isinstance(number_2, str):
        raise TypeError("Phải truyền kiểu số vào")
    
    number_1 = number_1 + 10
    return number_1

help(sum)

# try:
#     result = sum(3, 2)
    
# except ValueError:
#     print(sum(0, 3))
#     print("Chạy dòng 2")
    
# except TypeError:
#     print(sum(0, 3))
#     print("Chạy dòng 3")

# else:
#     result += 10
#     print(result)

# finally:
#     print("Hoàn tất")
    
# def main():
#     print(sum())
#     print(number_1)

# if __name__ == "__main__":
#     main()

# class Demo:
#     def __init__(self, content):
#         self.content = content
#         self.title = "Class"
        
# class Demo2:
#     def __init__(self, content):
#         self.content = content
        
#         self.title = "Class"
    
# demo_instance = Demo("Xin chào mọi người")
# # print(type(demo_instance))

# print(demo_instance.title)
# # print(isinstance(demo_instance, Demo2))

# print(type("Hello"))

# is_running = True

# i = 0

# while is_running:
#     print("Chạy while")
#     i += 1
    
#     if i > 10:
#         is_running = False
    
# else:
#     print("Chạy else")
