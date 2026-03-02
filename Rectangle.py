class Rectangle:
    
    def __init__(self, height, width):
       
        self.height = height
        self.width = width
    
    def calculate_perimeter(self):
       
        return 2 * self.height + 2 * self.width
    
    def calculate_area(self):
      
        return self.height * self.width
    
    def print_rectangle(self):
        
        print("*" * self.width)
        
        for _ in range(self.height - 2):
            print("*" + " " * (self.width - 2) + "*")
        
        print("*" * self.width)
    
    def display_info(self):
       
        print("Rectangle Calculator")
        print(f"Height: {self.height}")
        print(f"Width: {self.width}")
        print(f"Perimeter: {self.calculate_perimeter()}")
        print(f"Area: {self.calculate_area()}")
        self.print_rectangle()


def main():
 
    while True:
        try:

            height = int(input("\nHeight: "))
            width = int(input("Width: "))
            
            if height <= 0 or width <= 0:
                print("Please enter positive numbers for height and width.")
                continue

            rect = Rectangle(height, width)
            rect.display_info()

            while True:
                continue_choice = input("\nContinue? (y/n): ").lower().strip()
                if continue_choice in ['y', 'n']:
                    break
                else:
                    print("Please enter 'y' or 'n'.")
            
            if continue_choice == 'n':
                print("Bye")
                break
        
        except ValueError:
            print("Invalid input. Please enter whole numbers for height and width.")


if __name__ == "__main__":
    main()
