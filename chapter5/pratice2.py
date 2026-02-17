import keyword
print(keyword.iskeyword("not"))



def main():
  color = "Red"
  match (color):
      case n if color == "Blue":
         print("Blue")
      case n if color == "Green":
         print("Green")   
      case _:
         print("Unknown color")    
if __name__ == "__main__":
    main() 