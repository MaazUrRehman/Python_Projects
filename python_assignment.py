


def calculate_circle_area(radius):
  import math
  return math.pi * radius * radius

if __name__ == "__main__":
  radius = float(input("Enter the radius of the circle: "))

  area = calculate_circle_area(radius)

  print(f"The area of the circle is {area:.2f}.")






  import math
def calculate_euclidean_distance(x1, y1, x2, y2):
  return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

if __name__ == "__main__":
  x1 = 1
  y1 = 2
  x2 = 3
  y2 = 4

  distance = calculate_euclidean_distance(x1, y1, x2, y2)

  print(f"The Euclidean distance between the two points is {distance:.2f}.")



def calculate_median(a, b, c):

    values = [a, b, c]    
    values.sort()
    
    median = values[1]  # The median is the middle value
    
    return median


try:
    a = float(input("Enter the first value: "))
    b = float(input("Enter the second value: "))
    c = float(input("Enter the third value: "))
    

    median = calculate_median(a, b, c)
    print("The median is:", median)
except ValueError:
    print("Invalid input. Please enter valid numeric values.")





def print_multiplication_table(number):
  for i in range(1, 11):
    print(f"{number} * {i} = {number * i}")

if __name__ == "__main__":
  number = int(input("Enter the number whose multiplication table you want to print: "))

  print_multiplication_table(number)






def is_palindrome(string):
  reversed_string = string[::-1]
  return string == reversed_string

if __name__ == "__main__":
  string = input("Enter a string: ")

  if is_palindrome(string):
    print("The string is a palindrome.")
  else:
    print("The string is not a palindrome.")



def print_pattern(pattern):
  
  for row in pattern:
    print(row)

if __name__ == "__main__":
  pattern = [
    "* * * * *",
    " * * * *",
    "  * * *",
    "   * *",
    "    *"
  ]

  print_pattern(pattern)



def is_vowel(char):
  """Checks if a character is a vowel.

  Args:
    char: The character to check.

  Returns:
    True if the character is a vowel, False otherwise.
  """
  vowels = "aeiou"
  return char in vowels

if __name__ == "__main__":
  char = input("Enter a character: ")

  if is_vowel(char):
    print("The character is a vowel.")
  else:
    print("The character is not a vowel.")







def is_even(num):

  return num % 2 == 0

if __name__ == "__main__":
  num = int(input("Enter a number: "))

  if is_even(num):
    print("The number is even.")
  else:
    print("The number is odd.")




def calculate_volume_of_sphere(radius):

  import math
  return (4 / 3) * math.pi * radius**3

if __name__ == "__main__":
  radius = float(input("Enter the radius of the sphere: "))

  volume = calculate_volume_of_sphere(radius)

  print(f"The volume of the sphere is {volume:.2f}.")





def calculate_bmi(height, weight):

  return weight / height**2

if __name__ == "__main__":
  height = float(input("Enter your height in meters: "))
  weight = float(input("Enter your weight in kilograms: "))

  bmi = calculate_bmi(height, weight)

  print(f"Your BMI is {bmi:.2f}.")
