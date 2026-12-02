#section A
#1 
matplotlib is a python library that is used for visualized data structure in the form of various graph
#2
it is used because plt creates as a shortcut for matplotlib.pyplot and np creates a shortcut for numpy which make calling function easily
#3
plot() function is used to plot the graph and show() function is used to display the graph
#4
marker are the visual point point on the graph. two marker are 'o' and 's'
#5
x axis represents the different variable and categories and y axis represents the values.
#6
#a
x stores [1, 2, 3, 4] and y stores [2, 4, 6, 8].
#b
It displays a circle symbol at each plotted data point (1, 2), (2, 4), (3, 6), and (4, 8).
#c
A line graph
#d
it displays the final plotted graph on the screen.
#7
#a
plt.title("Student Marks")
#b
plt.xlabel("days")
#c
plt.ylabel("temperature")
#d
plt.show()
#8
import matplotlib.pyplot as plt

 
x = [1, 2, 3, 4, 5]
y = [5, 10, 15, 20, 25]

 
plt.plot(x, y)

 
plt.title("Line Plot")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")

 
plt.show()

#9
import matplotlib.pyplot as plt

x = [0, 1, 2, 3]
y = [3, 5, 7, 9]

plt.plot(x, y, marker='s')
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()

#10
import matplotlib.pyplot as plt
x = [0, 1, 2, 3]
y = [3, 5, 7, 9]

plt.plot(x, y, marker='s')
plt.title('Simple Graph')
plt.xlabel('X values')
plt.ylabel('Y values')
plt.show()
