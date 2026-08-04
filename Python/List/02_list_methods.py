stu = ["Laboni", "Ratul", "Samia", "Herry", "Oishi", "Masiha"]

stu.append("JEFFY")
stu.insert(2, "Jeffy")
stu.remove("Ratul")     #kono item remove korar jonno remove method use kora hoy
stu.pop(5)          #pop() faka thakle last item remove kore
                    #pop index diyeo kora jay
print(stu)


roll = [1, 7, 0, 2, 9]
roll.sort()
print(roll)
roll.extend(stu)            #koyekta list add kra jabe
print("After Extend:", roll)
