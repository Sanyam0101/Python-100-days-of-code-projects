class user:
    def __init__(self,user_id=None,user_name=None):
        self.id = user_id
        self.name = user_name
        self.follower = 0
        self.following = 0
    def follow(self,user):
        user.follower += 1
        user.following += 1

user1 = user("001", "Garg")
user2 = user("002", "Rahul")
print(user1.id)
print(user1.name)
print(user2.id)
print(user2.name)
user1.follow(user2)
user2.follow(user1)
print(user1.follower)
print(user1.following)
print(user2.follower)
print(user2.following)


# class Car:
#     def __init__(self,make,model,year):
#         self.make = make
#         self.model = model
#         self.year = year
#         self.odometer_reading = 0