# import numpy as np

# # Input array
# arr = np.array([10, 20, 30, 40, 50])

# # Another array for correlation
# arr2 = np.array([15, 25, 35, 45, 55])

# # Calculations
# mean = np.mean(arr)
# median = np.median(arr)
# std_dev = np.std(arr)
# variance = np.var(arr)

# # Correlation coefficient
# correlation = np.corrcoef(arr, arr2)

# # Display results
# print("Array:", arr)
# print("Mean:", mean)
# print("Median:", median)
# print("Standard Deviation:", std_dev)
# print("Variance:", variance)
# print("Correlation Coefficient:\n", correlation)


try:
    def c_to_f():
        c = float(input("Enter an num: "))
        f = (c * 9/5) + 32
        return f
    
    
    def f_to_c():
        f = float(input("Enter an num: "))
        c = (f - 32) * 5/9
        return c
    
    
    
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")   
    
    choice = int(input("Choose an option (1 or 2): "))
    
    
    if choice == 1:
        rsult = c_to_f()
        print(f"Temperature in Fahrenheit: {rsult}")
    elif choice == 2:   
        result = f_to_c()
        print(f"Temperature in Celsius: {result}")
        
        
        
except ValueError:
    print("Invalid input. Please enter a valid number.")        
        