
# class Snake:
#     def __init__(self, canvas, case_size, length, color):
#         self.head = [case_size*length, 0, case_size*(length + 1), case_size]
#         #On dessine la tête
#         canvas.create_rectangle(self.head[0], self.head[1], self.head[2], self.head[3], fill=color) 
        
#         self.body = []
#         for i in range(length):
#             #On créé la case
#             case = [case_size*i, 0, case_size*(i+1), case_size]
#             self.body.append(case)

#             #On affiche la case
#             canvas.create_rectangle(case[0], case[1], case[2], case[3], fill=color) 

#         self.length = len(self.body)

        
t = [1, 2, 3, 4, 5]
# print(t)

# t.insert(0, 0)
n = t.pop()
print(t, n)

# print(dir(t))
