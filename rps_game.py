import random
import os

class RockPaperScissors:
    def __init__(self):
        self.choices = ["rock", "paper", "scissors"]
        self.player_score = 0
        self.computer_score = 0
        self.rounds_played = 0
        
    def clear_screen(self):
        """Clear the terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def display_welcome(self):
        """Display welcome message and rules"""
        print("=" * 50)
        print("🎮 WELCOME TO ROCK PAPER SCISSORS! 🎮")
        print("=" * 50)
        print("\nRules:")
        print("• Rock crushes Scissors")
        print("• Paper covers Rock")
        print("• Scissors cuts Paper")
        print("\nCommands:")
        print("• Type 'rock', 'paper', or 'scissors' to play")
        print("• Type 'score' to see current score")
        print("• Type 'quit' or 'exit' to end game")
        print("=" * 50)
    
    def get_player_choice(self):
        """Get and validate player input"""
        while True:
            choice = input("\nYour choice (rock/paper/scissors): ").lower().strip()
            
            if choice in ['quit', 'exit']:
                return 'quit'
            elif choice == 'score':
                self.display_score()
                continue
            elif choice in self.choices:
                return choice
            else:
                print("❌ Invalid choice! Please enter 'rock', 'paper', or 'scissors'")
    
    def get_computer_choice(self):
        """Generate random computer choice"""
        return random.choice(self.choices)
    
    def determine_winner(self, player_choice, computer_choice):
        """Determine the winner of a round"""
        if player_choice == computer_choice:
            return "tie"
        
        winning_combinations = {
            ("rock", "scissors"): "player",
            ("paper", "rock"): "player",
            ("scissors", "paper"): "player",
            ("scissors", "rock"): "computer",
            ("rock", "paper"): "computer",
            ("paper", "scissors"): "computer"
        }
        
        return winning_combinations.get((player_choice, computer_choice), "tie")
    
    def display_choices(self, player_choice, computer_choice):
        """Display the choices with emojis"""
        emoji_map = {
            "rock": "🪨",
            "paper": "📄",
            "scissors": "✂️"
        }
        
        print(f"\nYou chose: {emoji_map[player_choice]} {player_choice.title()}")
        print(f"Computer chose: {emoji_map[computer_choice]} {computer_choice.title()}")
    
    def display_result(self, winner):
        """Display round result and update scores"""
        print("-" * 30)
        
        if winner == "tie":
            print("🤝 It's a tie!")
        elif winner == "player":
            print("🎉 You win this round!")
            self.player_score += 1
        else:
            print("🤖 Computer wins this round!")
            self.computer_score += 1
        
        self.rounds_played += 1
        print(f"Score: You {self.player_score} - {self.computer_score} Computer")
        print("-" * 30)
    
    def display_score(self):
        """Display current game statistics"""
        print("\n📊 GAME STATISTICS")
        print("-" * 20)
        print(f"Rounds played: {self.rounds_played}")
        print(f"Your wins: {self.player_score}")
        print(f"Computer wins: {self.computer_score}")
        print(f"Ties: {self.rounds_played - self.player_score - self.computer_score}")
        
        if self.rounds_played > 0:
            win_rate = (self.player_score / self.rounds_played) * 100
            print(f"Your win rate: {win_rate:.1f}%")
        print("-" * 20)
    
    def display_final_score(self):
        """Display final game summary"""
        print("\n🎯 FINAL RESULTS")
        print("=" * 30)
        self.display_score()
        
        if self.player_score > self.computer_score:
            print("🏆 Congratulations! You won overall!")
        elif self.computer_score > self.player_score:
            print("🤖 Computer won overall! Better luck next time!")
        else:
            print("🤝 Overall tie game! Great match!")
        
        print("Thanks for playing! 👋")
        print("=" * 30)
    
    def play_game(self):
        """Main game loop"""
        self.clear_screen()
        self.display_welcome()
        
        while True:
            player_choice = self.get_player_choice()
            
            if player_choice == 'quit':
                break
            
            computer_choice = self.get_computer_choice()
            self.display_choices(player_choice, computer_choice)
            
            winner = self.determine_winner(player_choice, computer_choice)
            self.display_result(winner)
            
            # Ask if player wants to continue
            if self.rounds_played > 0 and self.rounds_played % 5 == 0:
                continue_game = input("\nContinue playing? (y/n): ").lower().strip()
                if continue_game in ['n', 'no']:
                    break
        
        self.display_final_score()

def main():
    """Main function to start the game"""
    game = RockPaperScissors()
    game.play_game()

if __name__ == "__main__":
    main()