class Notification:
    def send(self):
        print("This is notification")
    
        
class EmailNotification(Notification):
    def send(self):
        print("This is Email Ntification")        
        
class SMSNotification(Notification):
    def send(self):
        print("This is SMS Ntification")        
             
c1=Notification()
c2=EmailNotification()
c3=SMSNotification()             

lst=[c1,c2,c3]

for i in lst:
    i.send()