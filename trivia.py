import json
import random
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt
from rich.text import Text
from rich.progress import track
import time

console = Console() # creates an object instance from Console class

#------------------ Banner ---------------------
def banner():   
    console.clear()

    title = Text()
    title.append("WELCOME TO TRIVIA!", style="bold cyan")

    console.print(
        Panel(
            title,
            border_style="cyan",
            padding=(1, 4)
            )
        )

    console.print(
        "[dim]Are you smarter than a 6th grader?[/dim]\n"
        )

#------------------ Capital State Queries -----------------------
def states():
        with open('statecapital.json', 'r') as file:
            data = json.load(file)

        
        console.print("\nFor this trivia, you will be tested if you know the [underline]capital states[/underline] " \
        "of the United States of America.")
        print("We will keep track of your score.")

        amount = int(input("Type the number of questions you want to be asked (max 50): ")) # enters amount
        random.shuffle(data)
        new_data = data[0: amount]# data will go through each index based on amount
        
        score = 0
        progress_iterator = iter(track(range(amount), description="Step-by-step..."))


        for item in new_data:
            
            answer = input("What is the capital city of " + item["state"] + "? ")
            if answer == item["capital"]:
                console.print(f"[bold green]Correct! ✅ [/bold green]\n")
                score+=1
            else:
                console.print(f"[bold red]Wrong. ❌ [/bold red]The correct answer was: {item["capital"]}\n")
            time.sleep(0.5)
        console.print(f"Your score is [blink]{int((score/amount)*100)}%[/blink]")
# -------------------------------------------------------
def main():
    banner() # displays banner

    print("Menu")
    print("1. State Capital")
    print("2. Exit")
    choice = int(input("Select an option: "))

    if(choice == 1):
        states()
    elif(choice == 2):
        print("Hope to see you again!")
        print('''    .-.  _
    | | / )
    | |/ /
   _|__ /_
  / __)-' )
  \  `(.-')
   > ._>-'
  / \/''')
        

if __name__ == "__main__":
    main()
