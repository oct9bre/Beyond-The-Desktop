import sys

def check_weather(temp):
    try:
        temp = float(temp)
        if temp > 40:
            print(f"Danger! Extreme Heat: {temp}°C")
            sys.exit(1) # نرسل كود فشل لـ Bash
        else:
            print(f"Weather is fine: {temp}°C")
            sys.exit(0) # نرسل كود نجاح لـ Bash
    except ValueError:
        print("Error: Please enter a valid number!")
        sys.exit(2) # كود خطأ خاص بالبيانات

if __name__ == "__main__":
    # sys.argv[1] هو المدخل الذي سيرسله Bash
    if len(sys.argv) > 1:
        check_weather(sys.argv[1])