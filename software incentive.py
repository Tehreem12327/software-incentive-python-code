""""
A software developer completes projects worth Rs. 500,000. 
If project completion rate is greater than 90%, they receive an incentive equal to 15% 
of project value."""

print("Welcome to Systems Limited")
project_worth= 500000
completion_rate= int(input("Enter ur project completion rate"))

if(completion_rate>90):
    print("yehhh! you'll recieve incentive of 15%")
    incentive = 500000*0.15
    print("Your total incentive is", incentive)
    project_value = incentive+project_worth
    print("Your project worth is:", project_value," Enjoy the moment and keep it up!")
