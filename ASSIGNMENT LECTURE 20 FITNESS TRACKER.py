from dateutil import parser




class Workout(object):
    ca_per_hr=200
    def __init__(self, start, end, calories=None):
      self.start =parser.parse(start)
      self.end = parser.parse(end)
      self.calories = calories
      self.icon = '😓'
      self.kind = 'Workout'
    def get_calories(self):
        if self.calories==None:
            return Workout.ca_per_hr*(self.end-self.start).total_seconds()/3600
        else:
            return self.calories
    def get_start(self):
        return self.start
    def get_duration(self):
        return (self.end-self.start)
    def get_end(self):
        return self.end
    def set_calories(self,calories):
        self.calories=calories
    def set_start(self,start):
        self.start=start
    def set_end(self,end):
        self.end=end
    def __str__(self):
       """Return a text-based graphical depiction of the workout"""
       width = 16
       retstr =  f"|{'–'*width}|\n"
       retstr += f"|{' ' *width}|\n"
       retstr += f"| {self.icon}{' '*(width-3)}|\n"  #assume width of icon is 2 chars - len('🏃🏽‍♀️');  doesn't do what you'd epxect
       retstr += f"| {self.kind}{' '*(width-len(self.kind)-1)}|\n"
       retstr += f"|{' ' *width}|\n"
       duration_str = str(self.get_duration())
       retstr += f"| {duration_str}{' '*(width-len(duration_str)-1)}|\n"
       cal_str = f"{round(self.get_calories(),1)}"
       retstr += f"| {cal_str} Calories {' '*(width-len(cal_str)-11)}|\n"

       retstr += f"|{' ' *width}|\n"
       retstr +=  f"|{'_'*width}|\n"

       return retstr
#my_workout=Workout("24/12/2025 7:07 PM","24/12/2025 11:07 PM")
#print(my_workout.get_calories())
#my_workout1=Workout("24/12/2025 7:07 PM","24/12/2025 9:07 PM",500)
#print(my_workout1.get_calories())


class RunWorkout(Workout):
    def __init__(self,start,end,elev=0,calories=None):
       super().__init__(start,end,calories)
       self.icon = '🏃🏽‍'
       self.kind = 'Running'
       self.elev = elev
    def get_evel(self):
        return self.evel
    def set_start(self,evel):
        self.elev=elev
#my_workout=RunWorkout("24/12/2025 7:07 PM","24/12/2025 11:07 PM")
#print(my_workout)


def workouttracker():
    print("1-Workingout\n2-Running")
    a1=input()
    if a1=="1": 
      print("Do you want to how much calories you have burnt?")
      a=input()
      if a=="NO" or a=="No" or a=="no":
        print("See you soon!")
      else:
        start=input("Enter starting training time: ")
        ending=input("Enter starting training time: ")
        my_workout=Workout(start,ending)
        print("Calories: ", my_workout)
        workouttracker()
    else: 
       print("Do you want to how much calories you have burnt?")
       a=input()
       if a=="NO" or a=="No" or a=="no":
         print("See you soon!")
       else:
        start=input("Enter starting training time: ")
        ending=input("Enter starting training time: ")
        my_workout=RunWorkout(start,ending)
        print("Calories: ", my_workout)
        workouttracker()
#workouttracker()


import tkinter as tk

window = tk.Tk()
window.title("Workout Tracker")
window.geometry("400x300")

label = tk.Label(window, text="Workout Tracker", font=("Arial", 20))
label.pack(pady=20)

button1 = tk.Button(window, text="Log Workout", width=20,)
button1.pack(pady=5)

button2 = tk.Button(window, text="Log Running", width=20)
button2.pack(pady=5)

button3 = tk.Button(window, text="View History", width=20)
button3.pack(pady=5)

window.mainloop()
    


