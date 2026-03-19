import matplotlib.pyplot as plt

x = [1,2,3,4] #horizontal axis
y = [10,20,15,20] #vertical axis

days = ["mon", "tues", "wed", "thur", "fri", "sat", "sun"] #x-axis
value  = [15,14,5,20,18,14,17] #y-axis

# plt.title("sales this week")
# plt.xlabel("days of the week") 
# plt.ylabel("sales per day")
# plt.plot(days,value, color="green", linestyle="-.", linewidth=2, marker="o", label="2026 data")
# plt.legend(loc="upper left") #it used to show to label on a specific location
# plt.grid(color="gray", linestyle="--") #add grid to the background of the graph fot beeter understanding

# plt.bar(days, value, color= "orange",  label="sales 2026") #bar is used to comparison for categories
# plt.pie(value, labels=days, autopct='%1.1f%%', colors=['gold', 'green', 'blue', 'yellow', 'pink', 'red', 'coral'] ) #pie chart used for percentage

hour = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16]
score = [84,93,74,27,25,96,26,90,45,87,38,64,21,97,35,76]
# score.sort()

# plt.hist(score, bins=5, color='purple', edgecolor='black') #histrogram used for showing range in a graph
# plt.scatter(hour, score, color="green", marker='^', label='student data') #2 variables like temp vs ice cream sale, hours study vs marks in example

# plt.scatter([1,2,3], [50,55,60], color="blue", label="class A")
# plt.scatter([1,2,3], [40,45,50], color="orange", label="class B")
# plt.xlabel("days")
# plt.ylabel("value")
# plt.title("product sale in whole week")
# plt.legend()
# plt.grid()

# -------------------- x subploting x --------------------

# plt.subplot(1,2,1) #1 row 2 col 1st subplot 
# plt.plot(x,y)
# plt.title("line chart")

# plt.subplot(1,2,2)#1 row 2 col 2nd subplot
# plt.bar(x,y)
# plt.title("bar chart")

# plt.show()

# fig, ax = plt.subplots(1,2, figsize = (10,5)) #(no of rows, no of columns, figsze=(width, height))
# ax[0].plot(x,y, color="blue")
# ax[0].set_title('line plot')

# ax[1].bar(x,y, color="green")
# ax[1].set_title("bar chart")

# fig.suptitle("comparison of line and bar charts") #main title

# plt.tight_layout() #perfectly showing the subplot and auto adjust
# plt.show()

# plt.plot(x,y,color="blue", marker="o")
# plt.title("simple line plot")
# plt.xlabel("X axis")
# plt.ylabel("y axis")

# plt.savefig("lineplot.png", dpi=300, bbox_inches="tight") #"folder_name/file_name.extension", dpi=300 for clear image, bbox_inches="tight" remove every blank spaces
# plt.show()