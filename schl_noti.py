# Base Class
class Notification:
    def send_message(self):
        print("Sending notification...")
# Subclass - Email Notification
class EmailNotification(Notification):
    def send_message(self):
        print("Sending notification via Email.")
        print("Email sent successfully!\n")
# Subclass - SMS Notification
class SMSNotification(Notification):
    def send_message(self):
        print("Sending notification via SMS.")
        print("SMS sent successfully!\n")


# Subclass - App Notification
class AppNotification(Notification):
    def send_message(self):
        print("Sending notification via Mobile App.")
        print("App notification delivered!\n")


# Polymorphism Demonstration
def notify_user(notification):
    notification.send_message()


# Creating Objects
email = EmailNotification()
sms = SMSNotification()
app = AppNotification()

# Calling the same method for different objects
notify_user(email)
notify_user(sms)
notify_user(app)