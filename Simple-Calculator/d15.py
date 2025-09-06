import argparse

parser = argparse.ArgumentParser(description="A Simple Calculator")

parser.add_argument("num1", type=float, help="First Number")
parser.add_argument("num2", type=float, help="Second number")
parser.add_argument("operation", choices=["add","sub","mul","div","mod"], help="Operations to be performed")

args= parser.parse_args()
print(args)

try:
    if (args.operation=="add"):
        print(f"The sum is {args.num1 + args.num2}")
    elif (args.operation=="sub"):
        print(f"The difference is {args.num1 - args.num2}")
    elif (args.operation=="mul"):
        print(f"The product is {args.num1 * args.num2}")
    elif (args.operation=="div"):
        try:
            print(f"The result is {args.num1 / args.num2}")
        except ZeroDivisionError as e:
            print(e)
    elif (args.operation=="mod"):
        print(f"The result is {args.num1 % args.num2}")

except:
    print("Invalid Operation!!!")