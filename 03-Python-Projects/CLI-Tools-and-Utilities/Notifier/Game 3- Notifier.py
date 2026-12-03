from plyer import notification
import time

def desktop_notifier(title, message,timeout):
    notification.notify(
        title=title,
        message=message,
        timeout=timeout,  
    )

if __name__ == "__main__":
    # Example usage
    notification_title = input("ENter title: ")
    notification_message = input("ENter mesg: ")
    notification_timeout = input("ENter time: ")

    desktop_notifier(notification_title, notification_message, notification_timeout)
    time.sleep(2)  # Sleep for 2 seconds to allow the notification to be displayed before the script exits
