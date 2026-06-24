
















from string.templatelib import convert


x = 1
print(type(x))

_x1 = 2
print(_x1)


x2_a = 3
print(x2_a)



#is this constant or variable? it is a variable because it can change
print(93.1)
print("123" + "abc")
SPAM23 = 12
print(SPAM23)
spam_23 = 12
_spam = 23
print(spam_23)
print(_spam)
x = 1 + 2 * 3 - 8 / 4
print(x)

#You must read the rate using input() and then convert it.
hrs = input("Enter Hours:")
rate = input("Enter Rate:")
h = float(hrs)
r = float(rate)
final_amount = h * r
if h <= 40:
   print(h * r )
elif h > 40:
    extra_hours = h - 40
    print( 40 * r + extra_hours * (1.5 * r))

def computepay(h, r):
    converted_hrs = float(h)
    converted_rate = float(r)
    final_amount = converted_hrs * converted_rate
    if converted_hrs <= 40:
        return final_amount
    elif converted_hrs > 40:
        extra_hours = converted_hrs - 40
        return 40 * converted_rate + extra_hours * (1.5 * converted_rate)

hrs = input("Enter Hours:")
rate = input("Enter Rate per hour:")
p = computepay(hrs, rate)
print("Pay", p)


