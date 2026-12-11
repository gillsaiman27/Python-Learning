# def main():
# #     m1 = input("\nEnter first movie name: ")
# #     m2 = input("Enter second movie name: ")
# #     m3 = input("Enter third movie name: ")  
    
#     m1 = "Intersteller"
#     m2 = "Inception"
#     m3 = "Matrix"
#     movies = []
#     movies.append(m1)
#     movies.append(m2)
#     movies.append(m3)  
    
#     print("")
#     print(movies)
#     print("\n--------------------------------------")
#     movies.sort()
#     print(movies)

#     print("---------------------------------------\n")


# if __name__ == "__main__":
#     main()





# # l1 = ["abc", "abba", "wow", "madam", "xyz"]
# l1 = [1,2,3,4,3,2,1]
# p_l1 = l1.copy()
# p_l1.reverse()
# print(l1)
# print(p_l1)

# if p_l1 == l1:
#     print("Palindrome")
# else:
#     print("Not Palindrome")




grades = ["C", "D", "A", "A", "B", "B", "A"]
# count = grades.count("A")
# print(f"'{count}' students have obtained 'A' grade.")
# grades.sort()
# print(grades)
for i in range(len(grades)):
    
    if grades[i] == "A":
        print(i)




   