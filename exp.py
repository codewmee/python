# # # a=int(input("enter a number"))
# # # b=int(input("enter a number"))
# # # c=int(input("enter a number"))

# # # if a>b and a>c:
# # #     print(f"{a} is the greatest number")
# # # elif b>a and b>c:
# # #     print(f"{b} is the greatest number")

# # # elif a==b and a==c:
# # #     print("all numbers are equal")
       
# # # else:   
# # #     print(f"{c} is the greatest number")



# # # a= float(input("enter a number"))
# # # b= float(input("enter a number"))
# # # c= float(input("enter a number"))


# # import tkinter as tk

# # # function to update display
# # def click(value):
# #     current = entry.get()
# #     entry.delete(0, tk.END)
# #     entry.insert(0, current + str(value))

# # # function to clear
# # def clear():
# #     entry.delete(0, tk.END)

# # # function to calculate result
# # def calculate():
# #     try:
# #         result = eval(entry.get())
# #         entry.delete(0, tk.END)
# #         entry.insert(0, result)
# #     except:
# #         entry.delete(0, tk.END)
# #         entry.insert(0, "Error")

# # # main window
# # root = tk.Tk()
# # root.title("Calculator")
# # root.geometry("300x400")

# # # display
# # entry = tk.Entry(root, font=("Arial", 20), bd=10, relief=tk.RIDGE, justify="right")
# # entry.pack(fill="both", ipadx=8, pady=10)

# # # buttons
# # buttons = [
# #     ('7', '8', '9', '/'),
# #     ('4', '5', '6', '*'),
# #     ('1', '2', '3', '-'),
# #     ('0', '.', '=', '+')
# # ]

# # for row in buttons:
# #     frame = tk.Frame(root)
# #     frame.pack(expand=True, fill="both")
    
# #     for btn in row:
# #         if btn == "=":
# #             action = calculate
# #         else:
# #             action = lambda x=btn: click(x)
        
# #         tk.Button(frame, text=btn, font=("Arial", 14), command=action)\
# #             .pack(side="left", expand=True, fill="both")

# # # clear button
# # tk.Button(root, text="C", font=("Arial", 14), command=clear, bg="red", fg="white")\
# #     .pack(fill="both")

# # root.mainloop()

# # # return()

# def avg():
#     a=int(input("enter a number"))
#     b=int(input("enter a number"))
#     c=int(input("enter a number"))
#     average=(a+b+c)/3
#     print(f"the average of {a},{b} and {c} is {average}")    
#     return average

# a=avg()
# print(f"the value of a is {a}")

def factorial(n):
    if n==1 or n==0:
        return 1 
    return n*factorial(n-1)


n=int(input("enter a number"))
fact= factorial(n)
print("the factorial of n is",n,fact)
    
